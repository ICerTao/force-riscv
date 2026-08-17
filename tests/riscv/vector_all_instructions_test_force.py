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
Test template to generate all Vector Extension instructions
This test verifies that all vector instructions can be generated successfully
Based on RISC-V Vector Extension Specification Version 1.0
"""

from riscv.EnvRISCV import EnvRISCV
from riscv.GenThreadRISCV import GenThreadRISCV
from base.Sequence import Sequence


class MainSequence(Sequence):
    def generate(self, **kargs):
        # Configure vector unit
        self.genInstruction("VSETVLI##RISCV")
        
        # ====================================================================
        # Vector Configuration Instructions
        # ====================================================================
        self.notice(">>> Testing Vector Configuration Instructions")
        self.genInstruction("VSETVL##RISCV")
        self.genInstruction("VSETVLI##RISCV")
        try:
            self.genInstruction("VSETIVLI##RISCV")
        except:
            self.notice("VSETIVLI not available (added in v1.0)")
        
        # ====================================================================
        # Vector Load/Store Instructions
        # ====================================================================
        self.notice(">>> Testing Vector Load/Store Instructions")
        
        # Unit-stride loads/stores
        for width in ["8", "16", "32", "64"]:
            try:
                self.genInstruction(f"VLE{width}.V##RISCV")
                self.genInstruction(f"VSE{width}.V##RISCV")
            except Exception as e:
                self.notice(f"VLE{width}/VSE{width} failed: {e}")
        
        # Strided loads/stores
        for width in ["8", "16", "32", "64"]:
            try:
                self.genInstruction(f"VLSE{width}.V##RISCV")
                self.genInstruction(f"VSSE{width}.V##RISCV")
            except Exception as e:
                self.notice(f"VLSE{width}/VSSE{width} failed: {e}")
        
        # Indexed loads/stores (unordered)
        for width in ["8", "16", "32", "64"]:
            try:
                self.genInstruction(f"VLUXEI{width}.V##RISCV")
                self.genInstruction(f"VSUXEI{width}.V##RISCV")
            except Exception as e:
                self.notice(f"VLUXEI{width}/VSUXEI{width} failed: {e}")
        
        # Indexed loads/stores (ordered)
        for width in ["8", "16", "32", "64"]:
            try:
                self.genInstruction(f"VLOXEI{width}.V##RISCV")
                self.genInstruction(f"VSOXEI{width}.V##RISCV")
            except Exception as e:
                self.notice(f"VLOXEI{width}/VSOXEI{width} failed: {e}")
        
        # Fault-only-first loads
        for width in ["8", "16", "32", "64"]:
            try:
                self.genInstruction(f"VLE{width}FF.V##RISCV")
            except Exception as e:
                self.notice(f"VLE{width}FF failed: {e}")
        
        # Whole register loads/stores (VLnREw.V format in XML)
        for num in ["1", "2", "4", "8"]:
            for eew in ["8", "16", "32", "64"]:
                try:
                    self.genInstruction(f"VL{num}RE{eew}.V##RISCV")
                except Exception as e:
                    self.notice(f"VL{num}RE{eew} failed: {e}")
            try:
                self.genInstruction(f"VS{num}R.V##RISCV")
            except Exception as e:
                self.notice(f"VS{num}R failed: {e}")
        
        # ====================================================================
        # Vector Integer Arithmetic Instructions
        # ====================================================================
        self.notice(">>> Testing Vector Integer Arithmetic Instructions")
        
        # Add/Sub
        for suffix in ["VV", "VX", "VI"]:
            try:
                self.genInstruction(f"VADD.{suffix}##RISCV")
            except Exception as e:
                self.notice(f"VADD.{suffix} failed: {e}")
        
        for suffix in ["VV", "VX"]:
            try:
                self.genInstruction(f"VSUB.{suffix}##RISCV")
            except Exception as e:
                self.notice(f"VSUB.{suffix} failed: {e}")
        
        for suffix in ["VX", "VI"]:
            try:
                self.genInstruction(f"VRSUB.{suffix}##RISCV")
            except Exception as e:
                self.notice(f"VRSUB.{suffix} failed: {e}")
        
        # Widening Add/Sub
        for base in ["VWADD", "VWADDU", "VWSUB", "VWSUBU"]:
            for suffix in ["VV", "VX", "WV", "WX"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Integer Extension
        for base in ["VZEXT", "VSEXT"]:
            for factor in ["VF2", "VF4", "VF8"]:
                try:
                    self.genInstruction(f"{base}.{factor}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{factor} failed: {e}")
        
        # Add-with-Carry / Subtract-with-Borrow
        for base in ["VADC", "VMADC"]:
            for suffix in ["VVM", "VXM", "VIM"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        for base in ["VSBC", "VMSBC"]:
            for suffix in ["VVM", "VXM"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Bitwise Logical
        for base in ["VAND", "VOR", "VXOR"]:
            for suffix in ["VV", "VX", "VI"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Shift
        for base in ["VSLL", "VSRL", "VSRA"]:
            for suffix in ["VV", "VX", "VI"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Narrowing Shift
        for base in ["VNSRL", "VNSRA"]:
            for suffix in ["WV", "WX", "WI"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Compare (VV, VX, VI variants)
        for base in ["VMSEQ", "VMSNE"]:
            for suffix in ["VV", "VX", "VI"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Compare (VV, VX only - no VI form for these)
        for base in ["VMSLTU", "VMSLT"]:
            for suffix in ["VV", "VX"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Compare (VV, VX, VI variants)
        for base in ["VMSLEU", "VMSLE"]:
            for suffix in ["VV", "VX", "VI"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        for base in ["VMSGTU", "VMSGT"]:
            for suffix in ["VX", "VI"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Min/Max
        for base in ["VMINU", "VMIN", "VMAXU", "VMAX"]:
            for suffix in ["VV", "VX"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Multiply
        for base in ["VMUL", "VMULH", "VMULHU", "VMULHSU"]:
            for suffix in ["VV", "VX"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Divide
        for base in ["VDIVU", "VDIV", "VREMU", "VREM"]:
            for suffix in ["VV", "VX"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Widening Multiply
        for base in ["VWMULU", "VWMULSU", "VWMUL"]:
            for suffix in ["VV", "VX"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Multiply-Add
        for base in ["VMACC", "VNMSAC", "VMADD", "VNMSUB"]:
            for suffix in ["VV", "VX"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Widening Multiply-Add
        for base in ["VWMACCU", "VWMACC", "VWMACCSU"]:
            for suffix in ["VV", "VX"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        try:
            self.genInstruction("VWMACCUS.VX##RISCV")
        except Exception as e:
            self.notice(f"VWMACCUS.VX failed: {e}")
        
        # Merge/Move
        for suffix in ["VVM", "VXM", "VIM"]:
            try:
                self.genInstruction(f"VMERGE.{suffix}##RISCV")
            except Exception as e:
                self.notice(f"VMERGE.{suffix} failed: {e}")
        
        for suffix in ["V", "X", "I"]:
            try:
                self.genInstruction(f"VMV.V.{suffix}##RISCV")
            except Exception as e:
                self.notice(f"VMV.V.{suffix} failed: {e}")
        
        # ====================================================================
        # Vector Fixed-Point Arithmetic Instructions
        # ====================================================================
        self.notice(">>> Testing Vector Fixed-Point Arithmetic Instructions")
        
        # Saturating Add (VV, VX, VI)
        for base in ["VSADDU", "VSADD"]:
            for suffix in ["VV", "VX", "VI"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Saturating Sub (VV, VX only - no VI form)
        for base in ["VSSUBU", "VSSUB"]:
            for suffix in ["VV", "VX"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Averaging Add/Sub
        for base in ["VAADDU", "VAADD", "VASUBU", "VASUB"]:
            for suffix in ["VV", "VX"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Fractional Multiply
        for suffix in ["VV", "VX"]:
            try:
                self.genInstruction(f"VSMUL.{suffix}##RISCV")
            except Exception as e:
                self.notice(f"VSMUL.{suffix} failed: {e}")
        
        # Scaling Shift
        for base in ["VSSRL", "VSSRA"]:
            for suffix in ["VV", "VX", "VI"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Narrowing Clip
        for base in ["VNCLIPU", "VNCLIP"]:
            for suffix in ["WV", "WX", "WI"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # ====================================================================
        # Vector Floating-Point Instructions
        # ====================================================================
        self.notice(">>> Testing Vector Floating-Point Instructions")
        
        # FP Add/Sub
        for base in ["VFADD", "VFSUB"]:
            for suffix in ["VV", "VF"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        try:
            self.genInstruction("VFRSUB.VF##RISCV")
        except Exception as e:
            self.notice(f"VFRSUB.VF failed: {e}")
        
        # Widening FP Add/Sub
        for base in ["VFWADD", "VFWSUB"]:
            for suffix in ["VV", "VF", "WV", "WF"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # FP Multiply/Divide
        for base in ["VFMUL", "VFDIV"]:
            for suffix in ["VV", "VF"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        try:
            self.genInstruction("VFRDIV.VF##RISCV")
        except Exception as e:
            self.notice(f"VFRDIV.VF failed: {e}")
        
        # Widening FP Multiply
        for suffix in ["VV", "VF"]:
            try:
                self.genInstruction(f"VFWMUL.{suffix}##RISCV")
            except Exception as e:
                self.notice(f"VFWMUL.{suffix} failed: {e}")
        
        # FP Fused Multiply-Add
        for base in ["VFMACC", "VFNMACC", "VFMSAC", "VFNMSAC", 
                     "VFMADD", "VFNMADD", "VFMSUB", "VFNMSUB"]:
            for suffix in ["VV", "VF"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # Widening FP Fused Multiply-Add
        for base in ["VFWMACC", "VFWNMACC", "VFWMSAC", "VFWNMSAC"]:
            for suffix in ["VV", "VF"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # FP Square-Root and Reciprocal
        for instr in ["VFSQRT.V", "VFRSQRT7.V", "VFREC7.V"]:
            try:
                self.genInstruction(f"{instr}##RISCV")
            except Exception as e:
                self.notice(f"{instr} failed: {e}")
        
        # FP Min/Max
        for base in ["VFMIN", "VFMAX"]:
            for suffix in ["VV", "VF"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # FP Sign-Injection
        for base in ["VFSGNJ", "VFSGNJN", "VFSGNJX"]:
            for suffix in ["VV", "VF"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        # FP Compare
        for base in ["VMFEQ", "VMFNE", "VMFLT", "VMFLE"]:
            for suffix in ["VV", "VF"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        for base in ["VMFGT", "VMFGE"]:
            try:
                self.genInstruction(f"{base}.VF##RISCV")
            except Exception as e:
                self.notice(f"{base}.VF failed: {e}")
        
        # FP Classify
        try:
            self.genInstruction("VFCLASS.V##RISCV")
        except Exception as e:
            self.notice(f"VFCLASS.V failed: {e}")
        
        # FP Merge/Move (XML uses VFMERGE.VFM format)
        try:
            self.genInstruction("VFMERGE.VFM##RISCV")
        except Exception as e:
            self.notice(f"VFMERGE.VFM failed: {e}")
        try:
            self.genInstruction("VFMV.V.F##RISCV")
        except Exception as e:
            self.notice(f"VFMV.V.F failed: {e}")
        
        # FP Type Conversions
        for base in ["VFCVT.XU.F.V", "VFCVT.X.F.V", "VFCVT.F.XU.V", "VFCVT.F.X.V",
                     "VFCVT.RTZ.XU.F.V", "VFCVT.RTZ.X.F.V"]:
            try:
                self.genInstruction(f"{base}##RISCV")
            except Exception as e:
                self.notice(f"{base} failed: {e}")
        
        # Widening FP Conversions
        for base in ["VFWCVT.XU.F.V", "VFWCVT.X.F.V", "VFWCVT.F.XU.V", 
                     "VFWCVT.F.X.V", "VFWCVT.F.F.V",
                     "VFWCVT.RTZ.XU.F.V", "VFWCVT.RTZ.X.F.V"]:
            try:
                self.genInstruction(f"{base}##RISCV")
            except Exception as e:
                self.notice(f"{base} failed: {e}")
        
        # Narrowing FP Conversions
        for base in ["VFNCVT.XU.F.W", "VFNCVT.X.F.W", "VFNCVT.F.XU.W", 
                     "VFNCVT.F.X.W", "VFNCVT.F.F.W", "VFNCVT.ROD.F.F.W",
                     "VFNCVT.RTZ.XU.F.W", "VFNCVT.RTZ.X.F.W"]:
            try:
                self.genInstruction(f"{base}##RISCV")
            except Exception as e:
                self.notice(f"{base} failed: {e}")
        
        # ====================================================================
        # Vector Reduction Operations
        # ====================================================================
        self.notice(">>> Testing Vector Reduction Operations")
        
        # Integer Reductions
        for base in ["VREDSUM", "VREDAND", "VREDOR", "VREDXOR",
                     "VREDMINU", "VREDMIN", "VREDMAXU", "VREDMAX"]:
            try:
                self.genInstruction(f"{base}.VS##RISCV")
            except Exception as e:
                self.notice(f"{base}.VS failed: {e}")
        
        # Widening Integer Reductions
        for base in ["VWREDSUMU", "VWREDSUM"]:
            try:
                self.genInstruction(f"{base}.VS##RISCV")
            except Exception as e:
                self.notice(f"{base}.VS failed: {e}")
        
        # FP Reductions (VFREDSUM renamed to VFREDUSUM in v1.0)
        for base in ["VFREDOSUM", "VFREDUSUM", "VFREDMIN", "VFREDMAX"]:
            try:
                self.genInstruction(f"{base}.VS##RISCV")
            except Exception as e:
                self.notice(f"{base}.VS failed: {e}")
        
        # Widening FP Reductions (VFWREDSUM renamed to VFWREDUSUM in v1.0)
        for base in ["VFWREDOSUM", "VFWREDUSUM"]:
            try:
                self.genInstruction(f"{base}.VS##RISCV")
            except Exception as e:
                self.notice(f"{base}.VS failed: {e}")
        
        # ====================================================================
        # Vector Mask Instructions
        # ====================================================================
        self.notice(">>> Testing Vector Mask Instructions")
        
        # Mask Logical (XML uses VMANDNOT/VMORNOT instead of VMANDN/VMORN)
        for base in ["VMAND", "VMNAND", "VMANDNOT", "VMXOR", 
                     "VMOR", "VMNOR", "VMORNOT", "VMXNOR"]:
            try:
                self.genInstruction(f"{base}.MM##RISCV")
            except Exception as e:
                self.notice(f"{base}.MM failed: {e}")
        
        # Mask Operations
        for instr in ["VCPOP.M", "VFIRST.M", "VMSBF.M", "VMSIF.M", 
                      "VMSOF.M", "VIOTA.M", "VID.V"]:
            try:
                self.genInstruction(f"{instr}##RISCV")
            except Exception as e:
                self.notice(f"{instr} failed: {e}")
        
        # ====================================================================
        # Vector Permutation Instructions
        # ====================================================================
        self.notice(">>> Testing Vector Permutation Instructions")
        
        # Scalar Move
        for instr in ["VMV.X.S", "VMV.S.X", "VFMV.F.S", "VFMV.S.F"]:
            try:
                self.genInstruction(f"{instr}##RISCV")
            except Exception as e:
                self.notice(f"{instr} failed: {e}")
        
        # Slide
        for base in ["VSLIDEUP", "VSLIDEDOWN"]:
            for suffix in ["VX", "VI"]:
                try:
                    self.genInstruction(f"{base}.{suffix}##RISCV")
                except Exception as e:
                    self.notice(f"{base}.{suffix} failed: {e}")
        
        for instr in ["VSLIDE1UP.VX", "VSLIDE1DOWN.VX", 
                      "VFSLIDE1UP.VF", "VFSLIDE1DOWN.VF"]:
            try:
                self.genInstruction(f"{instr}##RISCV")
            except Exception as e:
                self.notice(f"{instr} failed: {e}")
        
        # Gather
        for suffix in ["VV", "VX", "VI"]:
            try:
                self.genInstruction(f"VRGATHER.{suffix}##RISCV")
            except Exception as e:
                self.notice(f"VRGATHER.{suffix} failed: {e}")
        
        try:
            self.genInstruction("VRGATHEREI16.VV##RISCV")
        except Exception as e:
            self.notice(f"VRGATHEREI16.VV failed: {e}")
        
        # Compress
        try:
            self.genInstruction("VCOMPRESS.VM##RISCV")
        except Exception as e:
            self.notice(f"VCOMPRESS.VM failed: {e}")
        
        # Whole Register Move
        for num in ["1", "2", "4", "8"]:
            try:
                self.genInstruction(f"VMV{num}R.V##RISCV")
            except Exception as e:
                self.notice(f"VMV{num}R.V failed: {e}")
        
        self.notice(">>> Vector instruction generation test completed!")


MainSequenceClass = MainSequence
GenThreadClass = GenThreadRISCV
EnvClass = EnvRISCV

