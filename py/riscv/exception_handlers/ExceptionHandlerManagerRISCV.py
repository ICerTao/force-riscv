#
# Copyright (C) [2020] Futurewei Technologies, Inc.
#
# FORCE-RISCV is licensed under the Apache License, Version 2.0
#  (the "License"); you may not use this file except in compliance
#  with the License.  You may obtain a copy of the License at
#
#  http://www.apache.org/licenses/LICENSE-2.0
#
# THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES
# OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO
# NON-INFRINGEMENT, MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
# See the License for the specific language governing permissions and
# limitations under the License.
#
import itertools
import os

from base.exception_handlers.ExceptionHandlerAssignment import (
    ExceptionHandlerAssignmentRequest,
)
from base.exception_handlers.ExceptionHandlerAssignmentParser import (
    ExceptionHandlerAssignmentParser,
)
from base.exception_handlers.ExceptionHandlerManager import (
    ExceptionHandlerManager,
)
from base.exception_handlers.MemoryBankHandlerRegistry import (
    MemoryBankHandlerRegistry,
)
from riscv.MemoryBank import MemoryBankRISCV
from riscv.PrivilegeLevel import PrivilegeLevelRISCV
from riscv.SecurityState import SecurityStateRISCV
from riscv.exception_handlers.ExceptionClass import (
    ExceptionClassRISCV,
    InterruptClassRISCV,
)
from riscv.exception_handlers.HandlerSubroutineGenerator import (
    HandlerSubroutineGeneratorRISCV,
)
from riscv.exception_handlers.VectorInterruptHandlers import (
    getDefaultHandlerClass,
    INTERRUPT_HANDLER_MAP,
)


class ExceptionHandlerManagerRISCV(ExceptionHandlerManager):
    def __init__(self, gen_thread, factory):
        super().__init__(gen_thread, factory)

        self.mGenThread = gen_thread

        # Vector mode configuration (default: Direct mode)
        # Can be set via --option "VectorAsyncExceptionMode=1" on command line
        self.mVectorAsyncExceptionMode = False
        (vector_mode_opt, valid) = self.getOption("VectorAsyncExceptionMode")
        if valid and vector_mode_opt in ("1", "True", "true", "yes"):
            self.mVectorAsyncExceptionMode = True
            self.notice(
                "[ExceptionHandlerManagerRISCV] Vector mode enabled via option"
            )

        # Custom interrupt handlers for Vector mode
        # Key: InterruptClassRISCV, Value: (module_name, class_name)
        self.mCustomInterruptHandlers = {}

        for mem_bank in MemoryBankRISCV:
            self.memBankHandlerRegistryRepo.addMemoryBankHandlerRegistry(
                MemoryBankHandlerRegistry(gen_thread, mem_bank)
            )

    # return True if a particular exception can be redirected at a given
    # privilege level, based on General choices...
    def useTrapHandler(self, exceptionClassName, subexceptionClassName, privilegeLevel):
        if privilegeLevel == PrivilegeLevelRISCV.M:
            # trap redirection supported (for now) only from machine-mode...
            pass
        else:
            return False

        # translate exception class name into redirect-trap choices tree...
        (class_prefix, exception_name) = exceptionClassName.split(".")
        exc_choice_trees = {
            "INSTRUCTION_ADDRESS_MISALIGNED": "Redirect Trap - Instruction address misaligned",
            "INSTRUCTION_ACCESS_FAULT": "Redirect Trap - Instruction access fault",
            "ILLEGAL_INSTRUCTION": "Redirect Trap - Illegal instruction",
            "BREAKPOINT": "Redirect Trap - Breakpoint",
            "LOAD_ADDRESS_MISALIGNED": "Redirect Trap - Load address misaligned",
            "LOAD_ACCESS_FAULT": "Redirect Trap - Load access fault",
            "STORE_AMO_ADDRESS_MISALIGNED": "Redirect Trap - Store/AMO address misaligned",
            "STORE_AMO_ACCESS_FAULT": "Redirect Trap - Store/AMO access fault",
            "ENV_CALL_FROM_U_MODE": "Redirect Trap - Environment call from U-mode",
            "ENV_CALL_FROM_S_MODE": "Redirect Trap - Environment call from S-mode",
            "INSTRUCTION_PAGE_FAULT": "Redirect Trap - Instruction page fault",
            "LOAD_PAGE_FAULT": "Redirect Trap - Load page fault",
            "STORE_AMO_PAGE_FAULT": "Redirect Trap - Store/AMO page fault",
        }

        use_trap_handler = False

        try:
            # make the choice...
            choices = self.mGenThread.getChoicesTreeInfo(
                exc_choice_trees[exception_name], "GeneralChoices"
            )
            use_trap_handler = self.pickWeighted(choices) == "DoRedirect"
        except KeyError:
            # not all exceptions can be redirected...
            pass

        return use_trap_handler

    def registerDefaultExceptionHandlers(self):
        assignment_file_path = self.getDefaultAssignmentFilePath(self.default_set_name)
        assignment_parser = ExceptionHandlerAssignmentParser()
        handler_assignments = assignment_parser.parseHandlerAssignments(assignment_file_path)

        trap_handler_module_name = None
        trap_handler_class_name = None

        for handler_assignment in handler_assignments.items():
            (
                (exception_class_name, _),
                (handler_module_name, handler_class_name),
            ) = handler_assignment
            if "TRAP_REDIRECTION" in exception_class_name:
                trap_handler_module_name = handler_module_name
                trap_handler_class_name = handler_class_name
                continue

            self._assignHandler(
                handler_assignment,
                trap_handler_module_name,
                trap_handler_class_name,
            )

        self._assignSpecialHandlers()

    def configureHandlerMemory(self):
        (exc_memory, mem_size) = self.queryHandlerSetMemory("0")

        self.debugPrint("[ExceptionHandlerManagerRISCV] EXC MEMORY START: 0x%x" % exc_memory)
        repo = self.memBankHandlerRegistryRepo
        registry = repo.getMemoryBankHandlerRegistry(MemoryBankRISCV.DEFAULT)
        registry.mStartAddr = exc_memory

        exception_bounds_info_set = {
            "Function": "UpdateExceptionBounds",
            "memory_bounds": "%s,%s"
            % (
                exc_memory,
                mem_size,
            ),
        }
        self.exceptionRequest("UpdateHandlerInfo", exception_bounds_info_set)

    def getDefaultAssignmentFilePath(self, defaultSetName):
        assignment_file_name = "default_%s_exception_handlers.json" % defaultSetName.lower()
        assignment_file_path = os.path.join(os.path.dirname(__file__), assignment_file_name)
        return assignment_file_path

    def setVectorAsyncExceptionMode(self, aEnabled):
        """Enable or disable Vector mode for asynchronous exceptions (interrupts).

        In Vector mode (MODE=1), interrupts jump to BASE + 4*cause instead of
        BASE. Each interrupt type has its own entry point.

        In Direct mode (MODE=0, default), all exceptions/interrupts jump to BASE.

        Args:
            aEnabled: True to enable Vector mode, False for Direct mode
        """
        self.mVectorAsyncExceptionMode = aEnabled
        # Propagate setting to thread handler set
        if self.thread_handler_set is not None:
            self.thread_handler_set.setVectorMode(aEnabled)
        self.notice(
            "[ExceptionHandlerManagerRISCV] Vector async exception mode: %s"
            % ("ENABLED" if aEnabled else "DISABLED")
        )

    def isVectorAsyncExceptionMode(self):
        """Return whether Vector mode is enabled for async exceptions."""
        return self.mVectorAsyncExceptionMode

    def registerVectorInterruptHandler(
        self, aInterruptClass, aModuleName, aClassName
    ):
        """Register a custom interrupt handler for Vector mode.

        This allows users to provide custom handler classes for specific
        interrupt types (Timer, Software, External).

        Args:
            aInterruptClass: InterruptClassRISCV enum value
            aModuleName: Python module name containing the handler class
            aClassName: Name of the handler class

        Example:
            self.registerVectorInterruptHandler(
                InterruptClassRISCV.MACHINE_TIMER,
                "my_handlers",
                "MyTimerHandler"
            )
        """
        if not isinstance(aInterruptClass, InterruptClassRISCV):
            self.error(
                "registerVectorInterruptHandler: aInterruptClass must be "
                "InterruptClassRISCV enum, got %s" % type(aInterruptClass)
            )
        self.mCustomInterruptHandlers[aInterruptClass] = (aModuleName, aClassName)
        self.notice(
            "[ExceptionHandlerManagerRISCV] Registered custom handler for %s: %s.%s"
            % (aInterruptClass.name, aModuleName, aClassName)
        )

    def getInterruptHandlerInfo(self, aInterruptClass):
        """Get the handler module and class name for an interrupt type.

        Returns custom handler if registered, otherwise returns default handler.

        Args:
            aInterruptClass: InterruptClassRISCV enum value

        Returns:
            Tuple of (module_name, class_name)
        """
        if aInterruptClass in self.mCustomInterruptHandlers:
            return self.mCustomInterruptHandlers[aInterruptClass]

        # Return default handler info
        default_handler_class = getDefaultHandlerClass(aInterruptClass)
        return (
            "riscv.exception_handlers.VectorInterruptHandlers",
            default_handler_class.__name__,
        )

    # initialize vector base address registers for current thread from
    # exception set addresses
    def initializeVectorBaseAddressRegisters(self):
        mtvec_val = self.thread_handler_set.getVectorBaseAddress(
            PrivilegeLevelRISCV.M, SecurityStateRISCV.DEFAULT
        )

        # Set MODE bits based on vector mode configuration
        # MODE=0: Direct mode (all traps to BASE)
        # MODE=1: Vector mode (async interrupts to BASE + 4*cause)
        if self.mVectorAsyncExceptionMode:
            mtvec_val |= 0x1  # Set MODE=1 for Vector mode
            self.notice(
                "[ExceptionHandlerManagerRISCV] Setting mtvec to Vector mode: 0x%x"
                % mtvec_val
            )
        else:
            # MODE=0 is default, base address should be aligned
            self.notice(
                "[ExceptionHandlerManagerRISCV] Setting mtvec to Direct mode: 0x%x"
                % mtvec_val
            )

        self.initializeRegister("mtvec", mtvec_val)

        stvec_val = self.thread_handler_set.getVectorBaseAddress(
            PrivilegeLevelRISCV.S, SecurityStateRISCV.DEFAULT
        )

        if self.mVectorAsyncExceptionMode:
            stvec_val |= 0x1  # Set MODE=1 for Vector mode
            self.notice(
                "[ExceptionHandlerManagerRISCV] Setting stvec to Vector mode: 0x%x"
                % stvec_val
            )
        else:
            self.notice(
                "[ExceptionHandlerManagerRISCV] Setting stvec to Direct mode: 0x%x"
                % stvec_val
            )

        self.initializeRegister("stvec", stvec_val)

    def getExceptionClass(self, exceptionClassName):
        (
            exception_code_class_name,
            _,
            err_code_name,
        ) = exceptionClassName.partition(".")
        return ExceptionClassRISCV[err_code_name]

    def getMemoryBanks(self):
        return tuple(MemoryBankRISCV)

    def getPrivilegeLevelSecurityStateCombinations(self):
        combinations = itertools.product(PrivilegeLevelRISCV, SecurityStateRISCV)

        def filter_valid(aPrivLevelSecurityStateCombo):
            (priv_level, security_state) = aPrivLevelSecurityStateCombo
            valid = True
            if priv_level == PrivilegeLevelRISCV.U:
                valid = False

            return valid

        return filter(filter_valid, combinations)

    def _assignHandler(self, handlerAssignment, trapHandlerModuleName, trapHandlerClassName):
        (
            (exception_class_name, subexception_class_name),
            (handler_module_name, handler_class_name),
        ) = handlerAssignment
        exception_class = self.getExceptionClass(exception_class_name)

        subexception_class = None
        if subexception_class_name is not None:
            subexception_class = self.getExceptionClass(subexception_class_name)

        for (
            priv_level,
            security_state,
        ) in self.getPrivilegeLevelSecurityStateCombinations():
            if (trapHandlerClassName is not None) and self.useTrapHandler(
                exception_class_name, subexception_class_name, priv_level
            ):
                handler_module_name = trapHandlerModuleName
                handler_class_name = trapHandlerClassName

            handler_assignment_request = ExceptionHandlerAssignmentRequest(
                exception_class,
                (priv_level,),
                (security_state,),
                handler_module_name,
                handler_class_name,
                aMemBank=None,
                aSubexcClass=subexception_class,
            )

            self.thread_handler_set.assignSynchronousExceptionHandler(handler_assignment_request)

    def _assignSpecialHandlers(self):
        for registry in self.memBankHandlerRegistryRepo.getMemoryBankHandlerRegistries():
            generator = HandlerSubroutineGeneratorRISCV(
                self.genThread, self.factory, self.exceptions_stack
            )
            registry.mHandlerSubroutineGenerator = generator

            if self.fastMode():
                registry.registerExceptHandlerWithClassName(
                    "riscv.exception_handlers.FastExceptionHandlers",
                    "FastEmptyHandlerRISCV",
                    self.factory,
                    self.exceptions_stack,
                )
                self.thread_handler_set.assignAsynchronousExceptionHandler("FastEmptyHandlerRISCV")
            elif self.mVectorAsyncExceptionMode:
                # Vector mode: register handlers for each interrupt type
                self._registerVectorModeHandlers(registry)
            else:
                # Direct mode: use single asynchronous handler
                registry.registerExceptHandlerWithClassName(
                    "riscv.exception_handlers.AsynchronousHandlers",
                    "AsynchronousHandlerRISCV",
                    self.factory,
                    self.exceptions_stack,
                )
                self.thread_handler_set.assignAsynchronousExceptionHandler(
                    "AsynchronousHandlerRISCV"
                )

    def _registerVectorModeHandlers(self, aRegistry):
        """Register interrupt handlers for Vector mode.

        In Vector mode, we register separate handlers for each interrupt type:
        - Timer interrupts (M and S)
        - Software interrupts (M and S)
        - External interrupts (M and S)
        """
        self.notice(
            "[ExceptionHandlerManagerRISCV] Registering Vector mode interrupt handlers"
        )

        # Register handlers for each interrupt type
        for interrupt_class in InterruptClassRISCV:
            module_name, class_name = self.getInterruptHandlerInfo(interrupt_class)

            self.notice(
                "[ExceptionHandlerManagerRISCV] Registering %s handler: %s.%s"
                % (interrupt_class.name, module_name, class_name)
            )

            # Register the handler class with the registry
            aRegistry.registerExceptHandlerWithClassName(
                module_name,
                class_name,
                self.factory,
                self.exceptions_stack,
            )

        # Assign vector interrupt handlers to thread handler set
        self.thread_handler_set.assignVectorInterruptHandlers(
            self.mCustomInterruptHandlers
        )
