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
Test case to reproduce the divide-by-zero bug in VectorStridedLoadStoreOperand::CalculateStrideValue

Bug scenario:
- Trying to generate vlsseg7e32
- vsew = 64, lmul = 1, vl = 2
- This configuration may result in mElemCount = 1, causing:
  max_stride = max_stride_total / (vec_layout->mElemCount - 1)  
  to divide by zero when mElemCount == 1

This test should reproduce the floating point exception (SIGFPE).
"""

from riscv.EnvRISCV import EnvRISCV
from riscv.GenThreadRISCV import GenThreadRISCV
from base.Sequence import Sequence


class MainSequence(Sequence):
    def generate(self, **kargs):
        # Test case to reproduce divide-by-zero bug in CalculateStrideValue
        # Bug occurs when mElemCount == 1, causing division by (1-1) = 0
        
        self.notice(">>> Setting up vector configuration to reproduce divide-by-zero bug")
        
        # First, set up a configuration where vl=1
        # This will make mElemCount=1, which triggers the bug
        
        # Load value 1 into x5 for vl
        self.genInstruction("ADDI##RISCV", {"rd": 5, "rs1": 0, "simm12": 1})
        
        # vtype encoding: [7:0] = {reserved[7], vma[6], vta[5], vsew[4:2], vlmul[1:0]}
        # vsew=64 -> vsew[4:2] = 011 (e64), vlmul=1 -> vlmul[1:0] = 000 (m1)
        # vta=1, vma=1 -> bits [6:5] = 11
        # vtype = 0b1101_1000 = 0xD8
        self.genInstruction("VSETVLI##RISCV", {
            "rd": 6,  
            "rs1": 5,  # x5 contains 1
            "vtypei": 0xD8  # vsew=64, lmul=1, vta=1, vma=1
        })
        
        self.notice(">>> Configuration set: vl=1, vsew=64, lmul=1")
        self.notice(">>> Expected: mElemCount=1, causing divide-by-zero in CalculateStrideValue")
        
        # Now try to generate strided load instruction with vl=1
        # This should trigger the divide-by-zero bug:
        # max_stride = max_stride_total / (vec_layout->mElemCount - 1)
        # When mElemCount=1: max_stride = max_stride_total / 0 -> SIGFPE
        
        self.notice(">>> Attempting VLSE64.V with vl=1 (should trigger bug)")
        try:
            self.genInstruction("VLSE64.V##RISCV")
        except Exception as e:
            self.notice(f"VLSE64 Exception: {e}")
        
        self.notice(">>> Attempting VLSE32.V with vl=1")
        try:
            self.genInstruction("VLSE32.V##RISCV")
        except Exception as e:
            self.notice(f"VLSE32 Exception: {e}")
        
        self.notice(">>> Attempting VLSSEG2E32.V with vl=1")
        try:
            self.genInstruction("VLSSEG2E32.V##RISCV")
        except Exception as e:
            self.notice(f"VLSSEG2E32 Exception: {e}")
        
        # Also try with different vl values
        self.notice(">>> Now testing with vl=2")
        self.genInstruction("ADDI##RISCV", {"rd": 5, "rs1": 0, "simm12": 2})
        self.genInstruction("VSETVLI##RISCV", {
            "rd": 6,  
            "rs1": 5,
            "vtypei": 0xD8
        })
        
        try:
            self.genInstruction("VLSE64.V##RISCV")
        except Exception as e:
            self.notice(f"VLSE64 with vl=2 Exception: {e}")
        
        try:
            self.genInstruction("VLSSEG7E32.V##RISCV")
        except Exception as e:
            self.notice(f"VLSSEG7E32 Exception: {e}")
        
        self.notice(">>> Test completed (if we reach here, bug is fixed or not triggered)")


MainSequenceClass = MainSequence
GenThreadClass = GenThreadRISCV
EnvClass = EnvRISCV

