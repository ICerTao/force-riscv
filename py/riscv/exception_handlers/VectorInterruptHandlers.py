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
"""
Vector mode interrupt handlers for RISC-V.

This module provides handler classes for the three types of RISC-V interrupts
in Vector mode:
- Timer interrupts (MACHINE_TIMER, SUPERVISOR_TIMER)
- Software interrupts (MACHINE_SOFTWARE, SUPERVISOR_SOFTWARE)
- External interrupts (MACHINE_EXTERNAL, SUPERVISOR_EXTERNAL)

Users can inherit from these classes and override generateHandler() to
customize the interrupt handling behavior.
"""

from base.exception_handlers.ReusableSequence import ReusableSequence
from riscv.PrivilegeLevel import PrivilegeLevelRISCV
from riscv.exception_handlers.ExceptionHandlerContext import RegisterCallRole
from riscv.exception_handlers.ExceptionClass import InterruptClassRISCV


# ------------------------------------------------------------------------------
# VectorInterruptHandlerRISCV - Base class for Vector mode interrupt handlers
# ------------------------------------------------------------------------------


class VectorInterruptHandlerRISCV(ReusableSequence):
    """Base class for Vector mode interrupt handlers.

    This class provides the foundation for handling interrupts in RISC-V
    Vector mode. Users can inherit from this class or its subclasses
    (TimerInterruptHandlerRISCV, SoftwareInterruptHandlerRISCV,
    ExternalInterruptHandlerRISCV) and override generateHandler() to
    customize the interrupt handling behavior.

    In Vector mode, each interrupt type has its own entry point at
    BASE + 4 * cause, where cause is the interrupt code.
    """

    def __init__(self, aGenThread, aFactory, aStack):
        super().__init__(aGenThread, aFactory, aStack)
        self.mInterruptClass = None  # To be set by subclasses

    def generateHandler(self, **kwargs):
        """Generate the interrupt handler code.

        Override this method in subclasses to customize interrupt handling.

        Args:
            kwargs: Must contain 'handler_context' with ExceptionHandlerContext
        """
        try:
            handler_context = kwargs["handler_context"]
        except KeyError:
            self.error(
                "INTERNAL ERROR: handler_context argument missing in "
                "VectorInterruptHandlerRISCV.generateHandler()"
            )

        priv_level_str = handler_context.mPrivLevel
        priv_level = PrivilegeLevelRISCV[priv_level_str]

        self.notice(
            "[VectorInterruptHandler] Generating handler for %s at privilege level %s"
            % (self.mInterruptClass.name if self.mInterruptClass else "UNKNOWN", priv_level_str)
        )

        # Default implementation: just return from interrupt
        self.mAssemblyHelper.genExceptionReturn(priv_level)

    def getInterruptClass(self):
        """Return the interrupt class this handler handles."""
        return self.mInterruptClass


# ------------------------------------------------------------------------------
# TimerInterruptHandlerRISCV - Handler for timer interrupts
# ------------------------------------------------------------------------------


class TimerInterruptHandlerRISCV(VectorInterruptHandlerRISCV):
    """Handler for timer interrupts (MACHINE_TIMER, SUPERVISOR_TIMER).

    Timer interrupts are typically cleared by writing to the timer compare
    register (mtimecmp/stimecmp) via CLINT memory-mapped registers.

    Override generateHandler() to customize timer interrupt handling.
    """

    def __init__(self, aGenThread, aFactory, aStack, aInterruptClass=None):
        super().__init__(aGenThread, aFactory, aStack)
        # Default to machine timer if not specified
        self.mInterruptClass = aInterruptClass or InterruptClassRISCV.MACHINE_TIMER

    def generateHandler(self, **kwargs):
        """Generate the timer interrupt handler.

        Default implementation:
        1. Read mcause/scause to get interrupt information
        2. Clear timer interrupt (typically done via CLINT, here we just
           disable the timer interrupt enable bit temporarily)
        3. Return from interrupt

        Override this method to implement custom timer handling logic.
        """
        try:
            handler_context = kwargs["handler_context"]
        except KeyError:
            self.error(
                "INTERNAL ERROR: handler_context argument missing in "
                "TimerInterruptHandlerRISCV.generateHandler()"
            )

        handler_start_addr = self.getPEstate("PC")
        priv_level_str = handler_context.mPrivLevel
        priv_level = PrivilegeLevelRISCV[priv_level_str]

        self.notice(
            "[TimerInterruptHandler] ===== GENERATING TIMER INTERRUPT HANDLER ====="
        )
        self.notice(
            "[TimerInterruptHandler] Handler start address: 0x%x" % handler_start_addr
        )
        self.notice(
            "[TimerInterruptHandler] Privilege level: %s, Interrupt: %s"
            % (priv_level_str, self.mInterruptClass.name)
        )

        # Get scratch registers
        scratch_reg_indices = handler_context.getScratchRegisterIndices(
            RegisterCallRole.CALLER_SAVED
        )

        scratch_reg = scratch_reg_indices[0]
        mask_reg = scratch_reg_indices[1]

        # For timer interrupts, we typically need to:
        # 1. Disable timer interrupt or update mtimecmp
        # Here we clear the timer interrupt enable bit in xie
        ie_reg_name = "%sie" % priv_level.name.lower()

        # Determine which bit to clear based on interrupt class
        if self.mInterruptClass == InterruptClassRISCV.MACHINE_TIMER:
            timer_bit = 7  # MTIE
        elif self.mInterruptClass == InterruptClassRISCV.SUPERVISOR_TIMER:
            timer_bit = 5  # STIE
        else:
            timer_bit = 7  # Default to MTIE

        self.notice(
            "[TimerInterruptHandler] Clearing timer interrupt enable bit %d in %s"
            % (timer_bit, ie_reg_name)
        )

        # Read xie, clear timer bit, write back
        self.mAssemblyHelper.genReadSystemRegister(scratch_reg, ie_reg_name)

        # Generate mask: 1 << timer_bit, then invert it
        self.mAssemblyHelper.genMoveImmediate(mask_reg, 1 << timer_bit)
        self.mAssemblyHelper.genNotRegister(mask_reg)

        self.mAssemblyHelper.genAndRegister(scratch_reg, mask_reg)
        self.mAssemblyHelper.genWriteSystemRegister(ie_reg_name, scratch_reg)

        # Return from interrupt
        self.notice("[TimerInterruptHandler] Generating %sRET" % priv_level.name)
        self.mAssemblyHelper.genExceptionReturn(priv_level)

        handler_end_addr = self.getPEstate("PC")
        self.notice(
            "[TimerInterruptHandler] Handler size: %d bytes"
            % (handler_end_addr - handler_start_addr)
        )
        self.notice(
            "[TimerInterruptHandler] ===== TIMER INTERRUPT HANDLER GENERATED ====="
        )


# ------------------------------------------------------------------------------
# SoftwareInterruptHandlerRISCV - Handler for software interrupts
# ------------------------------------------------------------------------------


class SoftwareInterruptHandlerRISCV(VectorInterruptHandlerRISCV):
    """Handler for software interrupts (MACHINE_SOFTWARE, SUPERVISOR_SOFTWARE).

    Software interrupts are cleared by writing 0 to the corresponding bit
    in xip (mip/sip). However, MSIP is typically controlled via CLINT.

    Override generateHandler() to customize software interrupt handling.
    """

    def __init__(self, aGenThread, aFactory, aStack, aInterruptClass=None):
        super().__init__(aGenThread, aFactory, aStack)
        # Default to machine software if not specified
        self.mInterruptClass = aInterruptClass or InterruptClassRISCV.MACHINE_SOFTWARE

    def generateHandler(self, **kwargs):
        """Generate the software interrupt handler.

        Default implementation:
        1. Read mcause/scause
        2. Clear software interrupt pending bit in xip
        3. Return from interrupt

        Override this method to implement custom software interrupt handling.
        """
        try:
            handler_context = kwargs["handler_context"]
        except KeyError:
            self.error(
                "INTERNAL ERROR: handler_context argument missing in "
                "SoftwareInterruptHandlerRISCV.generateHandler()"
            )

        handler_start_addr = self.getPEstate("PC")
        priv_level_str = handler_context.mPrivLevel
        priv_level = PrivilegeLevelRISCV[priv_level_str]

        self.notice(
            "[SoftwareInterruptHandler] ===== GENERATING SOFTWARE INTERRUPT HANDLER ====="
        )
        self.notice(
            "[SoftwareInterruptHandler] Handler start address: 0x%x" % handler_start_addr
        )
        self.notice(
            "[SoftwareInterruptHandler] Privilege level: %s, Interrupt: %s"
            % (priv_level_str, self.mInterruptClass.name)
        )

        # Get scratch registers
        scratch_reg_indices = handler_context.getScratchRegisterIndices(
            RegisterCallRole.CALLER_SAVED
        )

        scratch_reg = scratch_reg_indices[0]
        mask_reg = scratch_reg_indices[1]

        # Clear software interrupt pending bit in xip
        ip_reg_name = "%sip" % priv_level.name.lower()

        # Determine which bit to clear based on interrupt class
        if self.mInterruptClass == InterruptClassRISCV.MACHINE_SOFTWARE:
            sw_bit = 3  # MSIP
        elif self.mInterruptClass == InterruptClassRISCV.SUPERVISOR_SOFTWARE:
            sw_bit = 1  # SSIP
        else:
            sw_bit = 3  # Default to MSIP

        self.notice(
            "[SoftwareInterruptHandler] Clearing software interrupt pending bit %d in %s"
            % (sw_bit, ip_reg_name)
        )

        # Read xip, clear software interrupt bit, write back
        self.mAssemblyHelper.genReadSystemRegister(scratch_reg, ip_reg_name)

        # Generate mask: 1 << sw_bit, then invert it
        self.mAssemblyHelper.genMoveImmediate(mask_reg, 1 << sw_bit)
        self.mAssemblyHelper.genNotRegister(mask_reg)

        self.mAssemblyHelper.genAndRegister(scratch_reg, mask_reg)
        self.mAssemblyHelper.genWriteSystemRegister(ip_reg_name, scratch_reg)

        # Return from interrupt
        self.notice("[SoftwareInterruptHandler] Generating %sRET" % priv_level.name)
        self.mAssemblyHelper.genExceptionReturn(priv_level)

        handler_end_addr = self.getPEstate("PC")
        self.notice(
            "[SoftwareInterruptHandler] Handler size: %d bytes"
            % (handler_end_addr - handler_start_addr)
        )
        self.notice(
            "[SoftwareInterruptHandler] ===== SOFTWARE INTERRUPT HANDLER GENERATED ====="
        )


# ------------------------------------------------------------------------------
# ExternalInterruptHandlerRISCV - Handler for external interrupts
# ------------------------------------------------------------------------------


class ExternalInterruptHandlerRISCV(VectorInterruptHandlerRISCV):
    """Handler for external interrupts (MACHINE_EXTERNAL, SUPERVISOR_EXTERNAL).

    External interrupts are typically generated by PLIC (Platform-Level
    Interrupt Controller) and cleared by completing the interrupt through
    PLIC's claim/complete mechanism.

    Override generateHandler() to customize external interrupt handling.
    """

    def __init__(self, aGenThread, aFactory, aStack, aInterruptClass=None):
        super().__init__(aGenThread, aFactory, aStack)
        # Default to machine external if not specified
        self.mInterruptClass = aInterruptClass or InterruptClassRISCV.MACHINE_EXTERNAL

    def generateHandler(self, **kwargs):
        """Generate the external interrupt handler.

        Default implementation:
        1. Read mcause/scause
        2. Disable external interrupt enable bit in xie
        3. Return from interrupt

        For real systems, you would need to interact with PLIC to
        claim and complete the interrupt. Override this method to
        implement proper PLIC handling.
        """
        try:
            handler_context = kwargs["handler_context"]
        except KeyError:
            self.error(
                "INTERNAL ERROR: handler_context argument missing in "
                "ExternalInterruptHandlerRISCV.generateHandler()"
            )

        handler_start_addr = self.getPEstate("PC")
        priv_level_str = handler_context.mPrivLevel
        priv_level = PrivilegeLevelRISCV[priv_level_str]

        self.notice(
            "[ExternalInterruptHandler] ===== GENERATING EXTERNAL INTERRUPT HANDLER ====="
        )
        self.notice(
            "[ExternalInterruptHandler] Handler start address: 0x%x" % handler_start_addr
        )
        self.notice(
            "[ExternalInterruptHandler] Privilege level: %s, Interrupt: %s"
            % (priv_level_str, self.mInterruptClass.name)
        )

        # Get scratch registers
        scratch_reg_indices = handler_context.getScratchRegisterIndices(
            RegisterCallRole.CALLER_SAVED
        )

        scratch_reg = scratch_reg_indices[0]
        mask_reg = scratch_reg_indices[1]

        # Disable external interrupt enable bit in xie
        ie_reg_name = "%sie" % priv_level.name.lower()

        # Determine which bit to clear based on interrupt class
        if self.mInterruptClass == InterruptClassRISCV.MACHINE_EXTERNAL:
            ext_bit = 11  # MEIE
        elif self.mInterruptClass == InterruptClassRISCV.SUPERVISOR_EXTERNAL:
            ext_bit = 9  # SEIE
        else:
            ext_bit = 11  # Default to MEIE

        self.notice(
            "[ExternalInterruptHandler] Clearing external interrupt enable bit %d in %s"
            % (ext_bit, ie_reg_name)
        )

        # Read xie, clear external interrupt bit, write back
        self.mAssemblyHelper.genReadSystemRegister(scratch_reg, ie_reg_name)

        # Generate mask: 1 << ext_bit, then invert it
        self.mAssemblyHelper.genMoveImmediate(mask_reg, 1 << ext_bit)
        self.mAssemblyHelper.genNotRegister(mask_reg)

        self.mAssemblyHelper.genAndRegister(scratch_reg, mask_reg)
        self.mAssemblyHelper.genWriteSystemRegister(ie_reg_name, scratch_reg)

        # Return from interrupt
        self.notice("[ExternalInterruptHandler] Generating %sRET" % priv_level.name)
        self.mAssemblyHelper.genExceptionReturn(priv_level)

        handler_end_addr = self.getPEstate("PC")
        self.notice(
            "[ExternalInterruptHandler] Handler size: %d bytes"
            % (handler_end_addr - handler_start_addr)
        )
        self.notice(
            "[ExternalInterruptHandler] ===== EXTERNAL INTERRUPT HANDLER GENERATED ====="
        )


# Mapping from interrupt class to default handler class
INTERRUPT_HANDLER_MAP = {
    InterruptClassRISCV.MACHINE_SOFTWARE: SoftwareInterruptHandlerRISCV,
    InterruptClassRISCV.SUPERVISOR_SOFTWARE: SoftwareInterruptHandlerRISCV,
    InterruptClassRISCV.MACHINE_TIMER: TimerInterruptHandlerRISCV,
    InterruptClassRISCV.SUPERVISOR_TIMER: TimerInterruptHandlerRISCV,
    InterruptClassRISCV.MACHINE_EXTERNAL: ExternalInterruptHandlerRISCV,
    InterruptClassRISCV.SUPERVISOR_EXTERNAL: ExternalInterruptHandlerRISCV,
}


def getDefaultHandlerClass(aInterruptClass):
    """Get the default handler class for the given interrupt class."""
    return INTERRUPT_HANDLER_MAP.get(aInterruptClass, VectorInterruptHandlerRISCV)
