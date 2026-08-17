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
from base.exception_handlers.PrivilegeLevelHandlerSet import (
    PrivilegeLevelHandlerSet,
)
from riscv.SecurityState import SecurityStateRISCV
from riscv.exception_handlers.ExceptionClass import (
    ExceptionClassRISCV,
    InterruptClassRISCV,
)
from riscv.exception_handlers.ExceptionHandlerContext import (
    ExceptionHandlerContext,
    ComprehensiveExceptionHandlerContext,
)
from riscv.exception_handlers.VectorInterruptHandlers import getDefaultHandlerClass


class PrivilegeLevelHandlerSetRISCV(PrivilegeLevelHandlerSet):
    def __init__(
        self,
        gen_thread,
        privLevel,
        memBankHandlerRegistryRepo,
        factory,
        exceptionsStack,
    ):
        super().__init__(
            gen_thread,
            privLevel,
            memBankHandlerRegistryRepo,
            factory,
            exceptionsStack,
        )

        self.handlersBoundaries = []

        # Vector mode interrupt handlers
        # Key: InterruptClassRISCV, Value: handler instance
        self.mInterruptHandlers = {}

        # Custom interrupt handler assignments
        # Key: InterruptClassRISCV, Value: (module_name, class_name)
        self.mCustomInterruptHandlers = {}

    # pick scratch registers to use in exception handlers
    def setupScratchRegisters(self):
        if len(self.scratchRegs) > 0:
            return

        # Exclude the zero register, implied register operands, the stack
        # pointer and the address table pointer
        excluded_regs = "0,1,2,%d" % self.address_table.tableIndex()
        if not self.fastMode():
            excluded_regs = "%d,%s" % (
                self.exceptions_stack.pointerIndex(),
                excluded_regs,
            )

        self.scratchRegs = self.getRandomGPRs(self._scratchRegisterCount(), exclude=excluded_regs)
        if not self.scratchRegs:
            raise RuntimeError(
                "Unable to allocate scratch registers required by exception handlers."
            )

    def generateHandlerSubroutines(self, aSecurityState):
        if not self.fastMode():
            default_mem_bank = aSecurityState.getDefaultMemoryBank()

            save_pc = self.getPEstate("PC")
            start_addr = self.nextCodeAddresses[default_mem_bank]
            self.setPEstate("PC", start_addr)
            repo = self.memBankHandlerRegistryRepo
            registry = repo.getMemoryBankHandlerRegistry(default_mem_bank)
            handler_context = self.createExceptionHandlerContext(0, default_mem_bank)

            generator = registry.mHandlerSubroutineGenerator
            generator.generateRoutine("TableWalk", handler_context=handler_context)

            end_addr = self.getPEstate("PC")
            self.setPEstate("PC", save_pc)
            self.nextCodeAddresses[default_mem_bank] = end_addr

    def getHandlerBoundaries(self, mem_bank):
        return self.handlersBoundaries

    def getSecurityStates(self):
        return tuple(SecurityStateRISCV)

    def getExceptionCodeClass(self):
        return ExceptionClassRISCV

    def recordSpecificHandlerBoundary(self, mem_bank, handler_name, start_addr, end_addr):
        self.handlersBoundaries.append((handler_name, start_addr, end_addr))

    def getAsynchronousHandlerErrorCode(self):
        return 63

    def getDispatchErrorCode(self):
        return 64

    def createExceptionHandlerContext(self, err_code, mem_bank):
        repo = self.memBankHandlerRegistryRepo
        registry = repo.getMemoryBankHandlerRegistry(mem_bank)
        if self.fastMode():
            handler_context = ExceptionHandlerContext(
                err_code,
                self.scratchRegs,
                self.privLevel.name,
                self.exceptions_stack,
                self.address_table,
                registry,
            )
        else:
            handler_context = ComprehensiveExceptionHandlerContext(
                err_code,
                self.scratchRegs,
                self.privLevel.name,
                self.exceptions_stack,
                self.address_table,
                registry,
            )
        self.notice(">>>>>> [PrivilegeLevelHandlerSetRISCV] handler_context")

        return handler_context

    def getInstructionLength(self):
        return 4

    def assignVectorInterruptHandlers(self, aCustomHandlers):
        """Assign custom interrupt handlers for Vector mode.

        Args:
            aCustomHandlers: Dict mapping InterruptClassRISCV to (module, class)
        """
        self.mCustomInterruptHandlers = aCustomHandlers
        self.notice(
            "[PrivilegeLevelHandlerSetRISCV] Assigned %d custom interrupt handlers"
            % len(aCustomHandlers)
        )

    def generateVectorInterruptHandler(self, aInterruptClass, aSecurityState):
        """Generate interrupt handler for a specific interrupt type in Vector mode.

        Args:
            aInterruptClass: InterruptClassRISCV enum value
            aSecurityState: Security state for which to generate the handler
        """
        self.debug(
            "[GENHANDLER] [%s] interrupt: %s\n"
            % (self.privLevel, aInterruptClass.name)
        )

        default_mem_bank = aSecurityState.getDefaultMemoryBank()
        repo = self.memBankHandlerRegistryRepo
        mem_bank_handler_registry = repo.getMemoryBankHandlerRegistry(default_mem_bank)

        # Get handler class name - use a unique name for each interrupt type
        # to ensure separate handler instances
        if aInterruptClass in self.mCustomInterruptHandlers:
            module_name, class_name = self.mCustomInterruptHandlers[aInterruptClass]
        else:
            handler_class = getDefaultHandlerClass(aInterruptClass)
            module_name = "riscv.exception_handlers.VectorInterruptHandlers"
            class_name = handler_class.__name__

        # Create a unique handler key for this privilege level and interrupt type
        handler_key = "%s_%s_%s" % (class_name, self.privLevel.name, aInterruptClass.name)

        # Create a new handler instance for this specific interrupt
        # We use requestExceptionHandler which creates if not exists
        handler = mem_bank_handler_registry.requestExceptionHandler(
            module_name,
            class_name,
            self.factory,
            self.exceptions_stack,
        )

        # Set the interrupt class on the handler
        if hasattr(handler, "mInterruptClass"):
            handler.mInterruptClass = aInterruptClass

        # Generate the handler routine
        save_pc = self.getPEstate("PC")
        start_addr = self.nextCodeAddresses[default_mem_bank]
        self.setPEstate("PC", start_addr)

        # Use a unique routine name for each interrupt type and privilege level
        routine_name = "Handler%s_%s" % (self.privLevel.name, aInterruptClass.name)

        self.notice(
            "[PrivilegeLevelHandlerSetRISCV] Generating %s handler at 0x%x, routine: %s"
            % (aInterruptClass.name, start_addr, routine_name)
        )

        err_code = self._getInterruptErrorCode(aInterruptClass)

        # Since the handler class has generateHandler method, we need to call it directly
        # instead of using generateRoutine which expects generate<RoutineName>
        handler._mRoutineStartAddresses[routine_name] = start_addr
        handler.generateHandler(
            handler_context=self.createExceptionHandlerContext(err_code, default_mem_bank)
        )

        end_addr = self.getPEstate("PC")
        self.setPEstate("PC", save_pc)
        self.nextCodeAddresses[default_mem_bank] = end_addr

        # Store handler reference and routine name for later use
        self.mInterruptHandlers[aInterruptClass] = (handler, routine_name)

        self.recordSpecificHandlerBoundary(default_mem_bank, err_code, start_addr, end_addr)

    def genJumpToVectorInterruptHandler(self, aInterruptClass, aSecurityState):
        """Generate a jump instruction to the interrupt handler.

        Args:
            aInterruptClass: InterruptClassRISCV enum value
            aSecurityState: Security state
        """
        if aInterruptClass not in self.mInterruptHandlers:
            self.error(
                "No handler generated for interrupt %s" % aInterruptClass.name
            )

        handler, routine_name = self.mInterruptHandlers[aInterruptClass]
        handler.jumpToRoutine(routine_name)

    def _getInterruptHandlerRoutineName(self, aInterruptClass):
        """Get the routine name for an interrupt handler.

        The routine name must match a method name in the handler class.
        VectorInterruptHandler classes use 'Handler' as the routine name
        since they all have a generateHandler method.

        Args:
            aInterruptClass: InterruptClassRISCV enum value

        Returns:
            Routine name string
        """
        # Use a unique routine name that includes privilege level and interrupt class
        # but the method in the handler class is just "generateHandler"
        return "Handler"

    def _getInterruptErrorCode(self, aInterruptClass):
        """Get a unique error code for an interrupt type.

        Uses codes 70+ for vector mode interrupts to avoid conflicts.
        """
        # Base code 70 + interrupt value
        return 70 + aInterruptClass.value
