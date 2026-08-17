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
# classes, code related to pc/stack alignment aborts...
from base.exception_handlers.ReusableSequence import ReusableSequence
from riscv.PrivilegeLevel import PrivilegeLevelRISCV
from riscv.exception_handlers.ExceptionHandlerContext import RegisterCallRole
from riscv.exception_handlers.ExceptionClass import InterruptClassRISCV

# -------------------------------------------------------------------------------------------------------
# AsynchronousHandlerRISCV - service asynchronous exceptions, ie, interrupts...
# -------------------------------------------------------------------------------------------------------


class AsynchronousHandlerRISCV(ReusableSequence):
    def __init__(self, aGenThread, aFactory, aStack):
        super().__init__(aGenThread, aFactory, aStack)

    def generateHandler(self, **kwargs):
        """Generate the asynchronous (interrupt) exception handler.

        This handler:
        1. Reads xcause to determine the interrupt type
        2. Clears the interrupt pending bit in xip for software interrupts
        3. Executes xRET to return from the interrupt
        """
        try:
            handler_context = kwargs["handler_context"]
        except KeyError:
            self.error(
                "INTERNAL ERROR: one or more arguments to "
                "AsynchronousHandlerRISCV generate method missing."
            )

        handler_start_addr = self.getPEstate("PC")
        priv_level_str = handler_context.mPrivLevel
        priv_level = PrivilegeLevelRISCV[priv_level_str]

        self.notice(
            "[AsynchronousHandlerRISCV] ===== GENERATING INTERRUPT HANDLER ====="
        )
        self.notice(
            "[AsynchronousHandlerRISCV] Handler start address: 0x%x"
            % handler_start_addr
        )
        self.notice(
            "[AsynchronousHandlerRISCV] Privilege level: %s" % priv_level_str
        )

        # Get scratch registers for handler operations
        scratch_reg_indices = handler_context.getScratchRegisterIndices(
            RegisterCallRole.CALLER_SAVED
        )

        # Use the first few registers for our operations
        cause_reg_index = scratch_reg_indices[0]
        int_code_reg_index = scratch_reg_indices[1]
        scratch_reg_index = scratch_reg_indices[2]
        mask_reg_index = scratch_reg_indices[3]

        self.notice(
            "[AsynchronousHandlerRISCV] Using scratch registers: "
            "cause=x%d, int_code=x%d, scratch=x%d, mask=x%d"
            % (cause_reg_index, int_code_reg_index, scratch_reg_index, mask_reg_index)
        )

        # Read xcause to get the interrupt code
        cause_reg_name = "%scause" % priv_level.name.lower()
        self.notice(
            "[AsynchronousHandlerRISCV] Reading %s register" % cause_reg_name
        )
        self.mAssemblyHelper.genReadSystemRegister(cause_reg_index, cause_reg_name)

        # Extract the interrupt code (drop the interrupt bit which is the MSB)
        self.notice(
            "[AsynchronousHandlerRISCV] Extracting interrupt code from cause register"
        )
        self.mAssemblyHelper.genShiftLeftImmediate(
            int_code_reg_index, 1, aSrcRegIndex=cause_reg_index
        )
        self.mAssemblyHelper.genShiftRightImmediate(int_code_reg_index, 1)

        # Clear the interrupt pending bit based on interrupt type
        # For software interrupts, we need to clear the SSIP/MSIP bit in xip
        self.notice(
            "[AsynchronousHandlerRISCV] Generating code to clear interrupt pending bit"
        )
        self._genClearInterruptPending(
            priv_level, int_code_reg_index, scratch_reg_index, mask_reg_index
        )

        # Return from the interrupt
        self.notice(
            "[AsynchronousHandlerRISCV] Generating %sRET instruction" % priv_level.name
        )
        self.mAssemblyHelper.genExceptionReturn(priv_level)

        handler_end_addr = self.getPEstate("PC")
        self.notice(
            "[AsynchronousHandlerRISCV] Handler end address: 0x%x" % handler_end_addr
        )
        self.notice(
            "[AsynchronousHandlerRISCV] Handler size: %d bytes"
            % (handler_end_addr - handler_start_addr)
        )
        self.notice(
            "[AsynchronousHandlerRISCV] ===== INTERRUPT HANDLER GENERATED ====="
        )

    def _genClearInterruptPending(
        self, aPrivLevel, aIntCodeRegIndex, aScratchRegIndex, aMaskRegIndex
    ):
        """Generate code to clear the interrupt pending bit in xip.

        For software interrupts, we clear the corresponding bit in xip:
        - SSIP (bit 1) for supervisor software interrupt
        - MSIP (bit 3) for machine software interrupt

        Timer and external interrupts are typically cleared by
        interacting with the timer/interrupt controller hardware.
        """
        ip_reg_name = "%sip" % aPrivLevel.name.lower()

        self.notice(
            "[AsynchronousHandlerRISCV] Clearing interrupt in %s register" % ip_reg_name
        )

        # Read current xip value
        self.mAssemblyHelper.genReadSystemRegister(aScratchRegIndex, ip_reg_name)

        # Generate mask: shift 1 left by interrupt code to get the pending bit
        # For software interrupts: code 1 -> bit 1 (SSIP), code 3 -> bit 3 (MSIP)
        self.mAssemblyHelper.genMoveImmediate(aMaskRegIndex, 1)
        self.genInstruction(
            "SLL##RISCV",
            {"rd": aMaskRegIndex, "rs1": aMaskRegIndex, "rs2": aIntCodeRegIndex},
        )

        # Invert the mask to clear the bit
        self.mAssemblyHelper.genNotRegister(aMaskRegIndex)

        # Clear the pending bit: xip = xip & ~mask
        self.mAssemblyHelper.genAndRegister(aScratchRegIndex, aMaskRegIndex)

        # Write back to xip
        self.mAssemblyHelper.genWriteSystemRegister(ip_reg_name, aScratchRegIndex)
        self.notice(
            "[AsynchronousHandlerRISCV] Interrupt pending bit cleared in %s"
            % ip_reg_name
        )
