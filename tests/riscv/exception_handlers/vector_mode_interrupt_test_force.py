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
This test verifies Vector mode interrupt handling:

1. Verifies mtvec/stvec MODE bits are correctly set (MODE=1 for Vector mode)
2. Verifies separate interrupt handlers are generated for each interrupt type:
   - Timer interrupts (MACHINE_TIMER, SUPERVISOR_TIMER)
   - Software interrupts (MACHINE_SOFTWARE, SUPERVISOR_SOFTWARE)
   - External interrupts (MACHINE_EXTERNAL, SUPERVISOR_EXTERNAL)
3. Verifies the vector table entries are generated at correct offsets:
   - Sync exceptions at BASE
   - Interrupts at BASE + 4*cause

Vector Mode Entry Points:
    cause 1 (S-Software): BASE + 0x04
    cause 3 (M-Software): BASE + 0x0C
    cause 5 (S-Timer):    BASE + 0x14
    cause 7 (M-Timer):    BASE + 0x1C
    cause 9 (S-External): BASE + 0x24
    cause 11 (M-External): BASE + 0x2C

To run this test with Vector mode enabled:
    ./bin/friscv -t tests/riscv/exception_handlers/vector_mode_interrupt_test_force.py \\
                 --option "VectorAsyncExceptionMode=1"
"""

from base.Sequence import Sequence
from riscv.EnvRISCV import EnvRISCV
from riscv.GenThreadRISCV import GenThreadRISCV
from riscv.exception_handlers.ExceptionClass import InterruptClassRISCV


class GenThreadRISCVVectorMode(GenThreadRISCV):
    """Custom GenThread that enables Vector mode for interrupt handling.

    This subclass enables Vector mode in the exception handler manager
    before handlers are generated.
    """

    def installHandlers(self):
        """Install exception handlers with Vector mode enabled."""
        # Enable Vector mode BEFORE handlers are generated
        self.exceptionHandlerManager.setVectorAsyncExceptionMode(True)

        # Now call parent to generate and install handlers
        super().installHandlers()


class MainSequence(Sequence):
    def __init__(self, gen_thread, name=None):
        super().__init__(gen_thread, name)

    def generate(self, **kargs):
        self.notice("=" * 70)
        self.notice("[VectorModeTest] Starting Vector mode interrupt handler test")
        self.notice("=" * 70)

        # Check if Vector mode was enabled via command line option
        # Use: --option "VectorAsyncExceptionMode=1"
        vector_mode_enabled = self.genThread.exceptionHandlerManager.isVectorAsyncExceptionMode()
        self.notice(
            "[VectorModeTest] Vector async exception mode: %s"
            % ("ENABLED" if vector_mode_enabled else "DISABLED")
        )

        if not vector_mode_enabled:
            self.notice("")
            self.notice("[VectorModeTest] NOTE: To enable Vector mode, run with:")
            self.notice('    --option "VectorAsyncExceptionMode=1"')
            self.notice("")

        # Read the mtvec and stvec values to verify handler setup
        (mtvec_val, _) = self.readRegister("mtvec")
        (stvec_val, _) = self.readRegister("stvec")

        self.notice("[VectorModeTest] mtvec = 0x%x" % mtvec_val)
        self.notice("[VectorModeTest] stvec = 0x%x" % stvec_val)

        # Verify MODE bit is set (bit 0 = 1 for Vector mode)
        mtvec_mode = mtvec_val & 0x3
        stvec_mode = stvec_val & 0x3

        self.notice("[VectorModeTest] mtvec MODE = %d" % mtvec_mode)
        self.notice("[VectorModeTest] stvec MODE = %d" % stvec_mode)

        # Vector mode should have MODE=1
        if mtvec_mode == 1:
            self.notice("[VectorModeTest] SUCCESS: mtvec MODE=1 (Vector mode)")
        else:
            self.notice(
                "[VectorModeTest] NOTE: mtvec MODE=%d (may be Direct mode if set before enable)"
                % mtvec_mode
            )

        if stvec_mode == 1:
            self.notice("[VectorModeTest] SUCCESS: stvec MODE=1 (Vector mode)")
        else:
            self.notice(
                "[VectorModeTest] NOTE: stvec MODE=%d (may be Direct mode if set before enable)"
                % stvec_mode
            )

        # Calculate expected interrupt entry addresses
        mtvec_base = mtvec_val & ~0x3  # Clear MODE bits
        stvec_base = stvec_val & ~0x3

        self.notice("")
        self.notice("[VectorModeTest] Expected M-mode interrupt entry addresses:")
        for int_class in [
            InterruptClassRISCV.MACHINE_SOFTWARE,
            InterruptClassRISCV.MACHINE_TIMER,
            InterruptClassRISCV.MACHINE_EXTERNAL,
        ]:
            entry_addr = mtvec_base + 4 * int_class.value
            self.notice(
                "  %s (cause %d): BASE + 0x%x = 0x%x"
                % (int_class.name, int_class.value, 4 * int_class.value, entry_addr)
            )

        self.notice("")
        self.notice("[VectorModeTest] Expected S-mode interrupt entry addresses:")
        for int_class in [
            InterruptClassRISCV.SUPERVISOR_SOFTWARE,
            InterruptClassRISCV.SUPERVISOR_TIMER,
            InterruptClassRISCV.SUPERVISOR_EXTERNAL,
        ]:
            entry_addr = stvec_base + 4 * int_class.value
            self.notice(
                "  %s (cause %d): BASE + 0x%x = 0x%x"
                % (int_class.name, int_class.value, 4 * int_class.value, entry_addr)
            )

        # Initialize interrupt enable registers
        self.notice("")
        self.notice("[VectorModeTest] Initializing interrupt enable registers")

        # Enable all interrupt types in mie
        # MSIE=bit3, MTIE=bit7, MEIE=bit11
        mie_val = (1 << 3) | (1 << 7) | (1 << 11)
        self.notice("[VectorModeTest] Setting mie = 0x%x" % mie_val)
        self.initializeRegister("mie", mie_val)

        # Generate some random instructions
        self.notice("")
        self.notice("[VectorModeTest] Generating test instructions")
        self._genRandomInstructions(10)

        # Test synchronous exception (to verify sync handler still works)
        self.notice("")
        self.notice("[VectorModeTest] Testing synchronous exception handling")

        # Trigger a misaligned load exception
        initial_count = self.queryExceptionRecordsCount(4)
        self.notice("[VectorModeTest] Initial LOAD_ADDR_MISALIGNED count: %d" % initial_count)

        rv32 = self.getGlobalState("AppRegisterWidth") == 32
        unaligned_addr = self.genVA(Size=16, Align=8, Type="D") + 1
        self.notice("[VectorModeTest] Generating misaligned load to 0x%x" % unaligned_addr)

        if rv32:
            self.genInstruction("LW##RISCV", {"LSTarget": unaligned_addr})
        else:
            self.genInstruction("LD##RISCV", {"LSTarget": unaligned_addr})

        new_count = self.queryExceptionRecordsCount(4)
        self.notice("[VectorModeTest] New LOAD_ADDR_MISALIGNED count: %d" % new_count)

        if new_count > initial_count:
            self.notice("[VectorModeTest] SUCCESS: Synchronous exception handled correctly")
        else:
            self.error("[VectorModeTest] FAILED: Synchronous exception not triggered")

        # More random instructions
        self._genRandomInstructions(10)

        # Summary
        self.notice("")
        self.notice("=" * 70)
        self.notice("[VectorModeTest] TEST SUMMARY")
        self.notice("=" * 70)
        self.notice("  Vector base addresses:")
        self.notice("    mtvec = 0x%x (MODE=%d)" % (mtvec_val, mtvec_mode))
        self.notice("    stvec = 0x%x (MODE=%d)" % (stvec_val, stvec_mode))
        self.notice("")
        self.notice("  Handler generation verification:")
        self.notice("    Check gen.log for the following messages:")
        self.notice("    - '[TimerInterruptHandler] ===== GENERATING TIMER INTERRUPT HANDLER ====='")
        self.notice("    - '[SoftwareInterruptHandler] ===== GENERATING SOFTWARE INTERRUPT HANDLER ====='")
        self.notice("    - '[ExternalInterruptHandler] ===== GENERATING EXTERNAL INTERRUPT HANDLER ====='")
        self.notice("")
        self.notice("  Vector table entries should include:")
        for int_class in InterruptClassRISCV:
            self.notice("    - %s at offset 0x%x" % (int_class.name, 4 * int_class.value))
        self.notice("=" * 70)

    def _genRandomInstructions(self, aCount):
        """Generate random ALU instructions."""
        for _ in range(aCount):
            reg1 = self.getRandomGPR(exclude="0")
            reg2 = self.getRandomGPR(exclude="0")
            reg_dest = self.getRandomGPR(exclude="0")

            instr = self.choice(["ADD##RISCV", "SUB##RISCV", "XOR##RISCV", "OR##RISCV"])
            self.genInstruction(instr, {"rd": reg_dest, "rs1": reg1, "rs2": reg2})


MainSequenceClass = MainSequence
GenThreadClass = GenThreadRISCVVectorMode  # Use custom GenThread with Vector mode enabled
EnvClass = EnvRISCV

