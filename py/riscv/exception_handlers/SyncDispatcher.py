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
from riscv.PrivilegeLevel import PrivilegeLevelRISCV
from riscv.exception_handlers.ExceptionHandlerContext import RegisterCallRole
from riscv.exception_handlers.SyncDispatcherBase import SyncDispatcherBaseRISCV


# Comprehensive Exception Handler dispatcher, to dispatch the sync exception
# handlers
class DefaultSyncDispatcher(SyncDispatcherBaseRISCV):
    def __init__(self, gen_thread, factory):
        super().__init__(gen_thread, factory)

    # Generate the necessary instructions to execute prior to dispatching to
    # exception handlers. These instructions should be generated once at the
    # top-level dispatch.
    #
    #  @param aHandlerContext A source for usable registers and other
    #       information useful in generating exception handler instructions.
    def processPreDispatch(self, aHandlerContext):
        priv_level = PrivilegeLevelRISCV[self.privilegeLevel]

        # Get scratch registers - we need these before saving to stack
        # because we need to check if this is an interrupt first
        scratch_reg_indices = aHandlerContext.getScratchRegisterIndices(
            RegisterCallRole.CALLER_SAVED
        )
        cause_reg_index = scratch_reg_indices[0]
        int_check_reg_index = scratch_reg_indices[1]
        zero_reg_index = 0  # x0 is always zero

        # Read xcause to determine if this is an interrupt or exception
        cause_reg_name = "%scause" % priv_level.name.lower()
        self.mAssemblyHelper.genReadSystemRegister(cause_reg_index, cause_reg_name)

        # Check if MSB is set (indicates interrupt in RISC-V)
        # Shift right by 63 bits (for RV64) to isolate MSB
        self.mAssemblyHelper.genShiftRightImmediate(
            int_check_reg_index, 63, aSrcRegIndex=cause_reg_index
        )

        # If MSB == 0, this is a synchronous exception, branch to sync handler
        # Branch offset: skip the interrupt handler code (9 instructions)
        # Interrupt handler instructions:
        #   SLLI, SRLI, CSRRS, ADDI, SLL, XORI, AND, CSRRW, MRET = 9 instructions
        #
        # Branch target calculation:
        #   - BEQ is at address X
        #   - Interrupt handler starts at X + 4 (after BEQ)
        #   - Interrupt handler is 9 instructions = 36 bytes
        #   - Sync exception handler starts at X + 4 + 36 = X + 40
        #   - Branch offset = 40 bytes = 20 half-words
        interrupt_handler_instr_count = 9
        # Offset = (interrupt_handler_instr_count * 4) + 4 (skip BEQ itself in address calc)
        # But RISC-V branch is relative to PC, and we want to land at X + 40
        # So offset in bytes = 40, offset in half-words = 20
        branch_offset_halfwords = (interrupt_handler_instr_count + 1) * 2  # 10 * 2 = 20
        self.mAssemblyHelper.genConditionalBranch(
            int_check_reg_index, zero_reg_index, branch_offset_halfwords, "EQ"
        )

        # ============== INTERRUPT HANDLER (MSB == 1) ==============
        self.notice("[SyncDispatcher] Generating inline interrupt handler for %s" % priv_level.name)
        self._genInterruptHandler(aHandlerContext, priv_level, cause_reg_index)

        # ============== SYNCHRONOUS EXCEPTION HANDLER ==============

        # Now proceed with normal synchronous exception handling
        caller_saved_reg_indices = aHandlerContext.getScratchRegisterIndices(
            RegisterCallRole.CALLER_SAVED
        )
        self.exceptionsStack.newStackFrame(caller_saved_reg_indices)

        scratch_reg_index = aHandlerContext.getScratchRegisterIndices(
            RegisterCallRole.TEMPORARY, 1
        )
        priv_level_reg_index = aHandlerContext.getScratchRegisterIndices(
            RegisterCallRole.PRIV_LEVEL_VALUE
        )
        cause_reg_index = aHandlerContext.getScratchRegisterIndices(RegisterCallRole.CAUSE_VALUE)
        err_code_reg_index = aHandlerContext.getScratchRegisterIndices(RegisterCallRole.EC_VALUE)

        self.mAssemblyHelper.genMoveImmediate(priv_level_reg_index, priv_level.value)
        self.mAssemblyHelper.genReadSystemRegister(
            cause_reg_index, ("%scause" % priv_level.name.lower())
        )

        # Drop the interrupt bit to isolate the error code
        self.mAssemblyHelper.genShiftLeftImmediate(
            err_code_reg_index, 1, aSrcRegIndex=cause_reg_index
        )
        self.mAssemblyHelper.genShiftRightImmediate(err_code_reg_index, 1)

        # Jump to the exception dispatch; return here afterward to unwind the
        # stack and return from the exception
        self.mAssemblyHelper.genRelativeBranchWithLink(
            (self.exceptionsStack.frameInstructionCount() + 2) * 2
        )

        self.exceptionsStack.freeStackFrame()
        self.mAssemblyHelper.genExceptionReturn(priv_level)

    def _genInterruptHandler(self, aHandlerContext, aPrivLevel, aCauseRegIndex):
        """Generate inline interrupt handler code.

        This handles asynchronous interrupts when in Direct mode, where all
        traps (both sync and async) jump to the same BASE address.

        The handler:
        1. Extracts interrupt code from xcause (drops MSB)
        2. Clears the interrupt pending bit in xip
        3. Returns via xRET
        """
        scratch_reg_indices = aHandlerContext.getScratchRegisterIndices(
            RegisterCallRole.CALLER_SAVED
        )
        int_code_reg_index = scratch_reg_indices[2]
        scratch_reg_index = scratch_reg_indices[3]
        mask_reg_index = scratch_reg_indices[4] if len(scratch_reg_indices) > 4 else scratch_reg_indices[1]

        # Extract interrupt code (drop MSB)
        self.mAssemblyHelper.genShiftLeftImmediate(
            int_code_reg_index, 1, aSrcRegIndex=aCauseRegIndex
        )
        self.mAssemblyHelper.genShiftRightImmediate(int_code_reg_index, 1)

        # Clear interrupt pending bit in xip
        ip_reg_name = "%sip" % aPrivLevel.name.lower()

        # Read current xip value
        self.mAssemblyHelper.genReadSystemRegister(scratch_reg_index, ip_reg_name)

        # Generate mask: 1 << interrupt_code
        self.mAssemblyHelper.genMoveImmediate(mask_reg_index, 1)
        self.genInstruction(
            "SLL##RISCV",
            {"rd": mask_reg_index, "rs1": mask_reg_index, "rs2": int_code_reg_index},
        )

        # Invert mask and clear the bit: xip = xip & ~mask
        self.mAssemblyHelper.genNotRegister(mask_reg_index)
        self.mAssemblyHelper.genAndRegister(scratch_reg_index, mask_reg_index)

        # Write back to xip
        self.mAssemblyHelper.genWriteSystemRegister(ip_reg_name, scratch_reg_index)

        # Return from interrupt
        self.mAssemblyHelper.genExceptionReturn(aPrivLevel)

    # Generate instructions to dispatch to exception handlers based on the
    # specified exception code class. These instructions may be generated
    # repeatedly: once for the top-level dispatch and potentially multiple
    # times at finer levels of dispatch granularity to handle various
    # subexception codes.
    #
    #  @param aHandlerContext A source for usable registers and other
    #       information useful in generating exception handler instructions.
    #  @param aExceptionCodeClass The class defining the possible exception
    #       codes for this level of dispatch granularity.
    def processDispatch(self, aHandlerContext, aExceptionCodeClass):
        (
            base_reg_index,
            offset_reg_index,
        ) = aHandlerContext.getScratchRegisterIndices(RegisterCallRole.TEMPORARY, 2)
        err_code_reg_index = aHandlerContext.getScratchRegisterIndices(RegisterCallRole.EC_VALUE)

        self.genInstruction("AUIPC##RISCV", {"rd": base_reg_index, "simm20": 0})
        self.mAssemblyHelper.genAddImmediate(base_reg_index, 20)

        # Use error code as word offset into the table
        self.mAssemblyHelper.genShiftLeftImmediate(
            offset_reg_index, 2, aSrcRegIndex=err_code_reg_index
        )
        self.mAssemblyHelper.genAddRegister(base_reg_index, offset_reg_index)
        self.genInstruction(
            "JALR##RISCV",
            {"rd": 0, "rs1": base_reg_index, "simm12": 0, "NoRestriction": 1},
        )
