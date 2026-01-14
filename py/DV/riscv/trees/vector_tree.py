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
# Updated to RISC-V Vector Extension Specification Version 1.0
#
from base.InstructionMap import InstructionMap


# ============================================================================
# Vector Configuration Instructions (Section 6)
# ============================================================================

vconfig_instructions = {
    "VSETVL##RISCV": 10,
    "VSETVLI##RISCV": 10,
    "VSETIVLI##RISCV": 10,
}

vconfig_map = InstructionMap("vconfig_instructions", vconfig_instructions)


# ============================================================================
# Vector Load/Store Instructions (Section 7)
# ============================================================================

# --- Unit-Stride Loads/Stores ---
vload_unit_stride_instructions = {
    "VLE8.V##RISCV": 10,
    "VLE16.V##RISCV": 10,
    "VLE32.V##RISCV": 10,
    "VLE64.V##RISCV": 10,
    "VLE128.V##RISCV": 10,
    "VLE256.V##RISCV": 10,
    "VLE512.V##RISCV": 10,
    "VLE1024.V##RISCV": 10,
}

vstore_unit_stride_instructions = {
    "VSE8.V##RISCV": 10,
    "VSE16.V##RISCV": 10,
    "VSE32.V##RISCV": 10,
    "VSE64.V##RISCV": 10,
    "VSE128.V##RISCV": 10,
    "VSE256.V##RISCV": 10,
    "VSE512.V##RISCV": 10,
    "VSE1024.V##RISCV": 10,
}

# --- Strided Loads/Stores ---
vload_strided_instructions = {
    "VLSE8.V##RISCV": 10,
    "VLSE16.V##RISCV": 10,
    "VLSE32.V##RISCV": 10,
    "VLSE64.V##RISCV": 10,
    "VLSE128.V##RISCV": 10,
    "VLSE256.V##RISCV": 10,
    "VLSE512.V##RISCV": 10,
    "VLSE1024.V##RISCV": 10,
}

vstore_strided_instructions = {
    "VSSE8.V##RISCV": 10,
    "VSSE16.V##RISCV": 10,
    "VSSE32.V##RISCV": 10,
    "VSSE64.V##RISCV": 10,
    "VSSE128.V##RISCV": 10,
    "VSSE256.V##RISCV": 10,
    "VSSE512.V##RISCV": 10,
    "VSSE1024.V##RISCV": 10,
}

# --- Indexed Loads/Stores (Unordered) ---
vload_indexed_unordered_instructions = {
    "VLUXEI8.V##RISCV": 10,
    "VLUXEI16.V##RISCV": 10,
    "VLUXEI32.V##RISCV": 10,
    "VLUXEI64.V##RISCV": 10,
}

vstore_indexed_unordered_instructions = {
    "VSUXEI8.V##RISCV": 10,
    "VSUXEI16.V##RISCV": 10,
    "VSUXEI32.V##RISCV": 10,
    "VSUXEI64.V##RISCV": 10,
}

# --- Indexed Loads/Stores (Ordered) ---
vload_indexed_ordered_instructions = {
    "VLOXEI8.V##RISCV": 10,
    "VLOXEI16.V##RISCV": 10,
    "VLOXEI32.V##RISCV": 10,
    "VLOXEI64.V##RISCV": 10,
}

vstore_indexed_ordered_instructions = {
    "VSOXEI8.V##RISCV": 10,
    "VSOXEI16.V##RISCV": 10,
    "VSOXEI32.V##RISCV": 10,
    "VSOXEI64.V##RISCV": 10,
}

# --- Fault-Only-First Loads ---
vload_fault_only_first_instructions = {
    "VLE8FF.V##RISCV": 10,
    "VLE16FF.V##RISCV": 10,
    "VLE32FF.V##RISCV": 10,
    "VLE64FF.V##RISCV": 10,
    "VLE128FF.V##RISCV": 10,
    "VLE256FF.V##RISCV": 10,
    "VLE512FF.V##RISCV": 10,
    "VLE1024FF.V##RISCV": 10,
}

# --- Segment Loads/Stores (Unit-Stride) ---
vload_segment_unit_stride_instructions = {
    "VLSEG2E8.V##RISCV": 10,
    "VLSEG2E16.V##RISCV": 10,
    "VLSEG2E32.V##RISCV": 10,
    "VLSEG2E64.V##RISCV": 10,
    "VLSEG3E8.V##RISCV": 10,
    "VLSEG3E16.V##RISCV": 10,
    "VLSEG3E32.V##RISCV": 10,
    "VLSEG3E64.V##RISCV": 10,
    "VLSEG4E8.V##RISCV": 10,
    "VLSEG4E16.V##RISCV": 10,
    "VLSEG4E32.V##RISCV": 10,
    "VLSEG4E64.V##RISCV": 10,
    "VLSEG5E8.V##RISCV": 10,
    "VLSEG5E16.V##RISCV": 10,
    "VLSEG5E32.V##RISCV": 10,
    "VLSEG5E64.V##RISCV": 10,
    "VLSEG6E8.V##RISCV": 10,
    "VLSEG6E16.V##RISCV": 10,
    "VLSEG6E32.V##RISCV": 10,
    "VLSEG6E64.V##RISCV": 10,
    "VLSEG7E8.V##RISCV": 10,
    "VLSEG7E16.V##RISCV": 10,
    "VLSEG7E32.V##RISCV": 10,
    "VLSEG7E64.V##RISCV": 10,
    "VLSEG8E8.V##RISCV": 10,
    "VLSEG8E16.V##RISCV": 10,
    "VLSEG8E32.V##RISCV": 10,
    "VLSEG8E64.V##RISCV": 10,
}

vstore_segment_unit_stride_instructions = {
    "VSSEG2E8.V##RISCV": 10,
    "VSSEG2E16.V##RISCV": 10,
    "VSSEG2E32.V##RISCV": 10,
    "VSSEG2E64.V##RISCV": 10,
    "VSSEG3E8.V##RISCV": 10,
    "VSSEG3E16.V##RISCV": 10,
    "VSSEG3E32.V##RISCV": 10,
    "VSSEG3E64.V##RISCV": 10,
    "VSSEG4E8.V##RISCV": 10,
    "VSSEG4E16.V##RISCV": 10,
    "VSSEG4E32.V##RISCV": 10,
    "VSSEG4E64.V##RISCV": 10,
    "VSSEG5E8.V##RISCV": 10,
    "VSSEG5E16.V##RISCV": 10,
    "VSSEG5E32.V##RISCV": 10,
    "VSSEG5E64.V##RISCV": 10,
    "VSSEG6E8.V##RISCV": 10,
    "VSSEG6E16.V##RISCV": 10,
    "VSSEG6E32.V##RISCV": 10,
    "VSSEG6E64.V##RISCV": 10,
    "VSSEG7E8.V##RISCV": 10,
    "VSSEG7E16.V##RISCV": 10,
    "VSSEG7E32.V##RISCV": 10,
    "VSSEG7E64.V##RISCV": 10,
    "VSSEG8E8.V##RISCV": 10,
    "VSSEG8E16.V##RISCV": 10,
    "VSSEG8E32.V##RISCV": 10,
    "VSSEG8E64.V##RISCV": 10,
}

# --- Segment Loads/Stores (Strided) ---
vload_segment_strided_instructions = {
    "VLSSEG2E8.V##RISCV": 10,
    "VLSSEG2E16.V##RISCV": 10,
    "VLSSEG2E32.V##RISCV": 10,
    "VLSSEG2E64.V##RISCV": 10,
    "VLSSEG3E8.V##RISCV": 10,
    "VLSSEG3E16.V##RISCV": 10,
    "VLSSEG3E32.V##RISCV": 10,
    "VLSSEG3E64.V##RISCV": 10,
    "VLSSEG4E8.V##RISCV": 10,
    "VLSSEG4E16.V##RISCV": 10,
    "VLSSEG4E32.V##RISCV": 10,
    "VLSSEG4E64.V##RISCV": 10,
    "VLSSEG5E8.V##RISCV": 10,
    "VLSSEG5E16.V##RISCV": 10,
    "VLSSEG5E32.V##RISCV": 10,
    "VLSSEG5E64.V##RISCV": 10,
    "VLSSEG6E8.V##RISCV": 10,
    "VLSSEG6E16.V##RISCV": 10,
    "VLSSEG6E32.V##RISCV": 10,
    "VLSSEG6E64.V##RISCV": 10,
    "VLSSEG7E8.V##RISCV": 10,
    "VLSSEG7E16.V##RISCV": 10,
    "VLSSEG7E32.V##RISCV": 10,
    "VLSSEG7E64.V##RISCV": 10,
    "VLSSEG8E8.V##RISCV": 10,
    "VLSSEG8E16.V##RISCV": 10,
    "VLSSEG8E32.V##RISCV": 10,
    "VLSSEG8E64.V##RISCV": 10,
}

vstore_segment_strided_instructions = {
    "VSSSEG2E8.V##RISCV": 10,
    "VSSSEG2E16.V##RISCV": 10,
    "VSSSEG2E32.V##RISCV": 10,
    "VSSSEG2E64.V##RISCV": 10,
    "VSSSEG3E8.V##RISCV": 10,
    "VSSSEG3E16.V##RISCV": 10,
    "VSSSEG3E32.V##RISCV": 10,
    "VSSSEG3E64.V##RISCV": 10,
    "VSSSEG4E8.V##RISCV": 10,
    "VSSSEG4E16.V##RISCV": 10,
    "VSSSEG4E32.V##RISCV": 10,
    "VSSSEG4E64.V##RISCV": 10,
    "VSSSEG5E8.V##RISCV": 10,
    "VSSSEG5E16.V##RISCV": 10,
    "VSSSEG5E32.V##RISCV": 10,
    "VSSSEG5E64.V##RISCV": 10,
    "VSSSEG6E8.V##RISCV": 10,
    "VSSSEG6E16.V##RISCV": 10,
    "VSSSEG6E32.V##RISCV": 10,
    "VSSSEG6E64.V##RISCV": 10,
    "VSSSEG7E8.V##RISCV": 10,
    "VSSSEG7E16.V##RISCV": 10,
    "VSSSEG7E32.V##RISCV": 10,
    "VSSSEG7E64.V##RISCV": 10,
    "VSSSEG8E8.V##RISCV": 10,
    "VSSSEG8E16.V##RISCV": 10,
    "VSSSEG8E32.V##RISCV": 10,
    "VSSSEG8E64.V##RISCV": 10,
}

# --- Segment Loads/Stores (Indexed) ---
vload_segment_indexed_instructions = {
    "VLXSEG2EI8.V##RISCV": 10,
    "VLXSEG2EI16.V##RISCV": 10,
    "VLXSEG2EI32.V##RISCV": 10,
    "VLXSEG2EI64.V##RISCV": 10,
    "VLXSEG3EI8.V##RISCV": 10,
    "VLXSEG3EI16.V##RISCV": 10,
    "VLXSEG3EI32.V##RISCV": 10,
    "VLXSEG3EI64.V##RISCV": 10,
    "VLXSEG4EI8.V##RISCV": 10,
    "VLXSEG4EI16.V##RISCV": 10,
    "VLXSEG4EI32.V##RISCV": 10,
    "VLXSEG4EI64.V##RISCV": 10,
    "VLXSEG5EI8.V##RISCV": 10,
    "VLXSEG5EI16.V##RISCV": 10,
    "VLXSEG5EI32.V##RISCV": 10,
    "VLXSEG5EI64.V##RISCV": 10,
    "VLXSEG6EI8.V##RISCV": 10,
    "VLXSEG6EI16.V##RISCV": 10,
    "VLXSEG6EI32.V##RISCV": 10,
    "VLXSEG6EI64.V##RISCV": 10,
    "VLXSEG7EI8.V##RISCV": 10,
    "VLXSEG7EI16.V##RISCV": 10,
    "VLXSEG7EI32.V##RISCV": 10,
    "VLXSEG7EI64.V##RISCV": 10,
    "VLXSEG8EI8.V##RISCV": 10,
    "VLXSEG8EI16.V##RISCV": 10,
    "VLXSEG8EI32.V##RISCV": 10,
    "VLXSEG8EI64.V##RISCV": 10,
}

vstore_segment_indexed_instructions = {
    "VSXSEG2EI8.V##RISCV": 10,
    "VSXSEG2EI16.V##RISCV": 10,
    "VSXSEG2EI32.V##RISCV": 10,
    "VSXSEG2EI64.V##RISCV": 10,
    "VSXSEG3EI8.V##RISCV": 10,
    "VSXSEG3EI16.V##RISCV": 10,
    "VSXSEG3EI32.V##RISCV": 10,
    "VSXSEG3EI64.V##RISCV": 10,
    "VSXSEG4EI8.V##RISCV": 10,
    "VSXSEG4EI16.V##RISCV": 10,
    "VSXSEG4EI32.V##RISCV": 10,
    "VSXSEG4EI64.V##RISCV": 10,
    "VSXSEG5EI8.V##RISCV": 10,
    "VSXSEG5EI16.V##RISCV": 10,
    "VSXSEG5EI32.V##RISCV": 10,
    "VSXSEG5EI64.V##RISCV": 10,
    "VSXSEG6EI8.V##RISCV": 10,
    "VSXSEG6EI16.V##RISCV": 10,
    "VSXSEG6EI32.V##RISCV": 10,
    "VSXSEG6EI64.V##RISCV": 10,
    "VSXSEG7EI8.V##RISCV": 10,
    "VSXSEG7EI16.V##RISCV": 10,
    "VSXSEG7EI32.V##RISCV": 10,
    "VSXSEG7EI64.V##RISCV": 10,
    "VSXSEG8EI8.V##RISCV": 10,
    "VSXSEG8EI16.V##RISCV": 10,
    "VSXSEG8EI32.V##RISCV": 10,
    "VSXSEG8EI64.V##RISCV": 10,
}

# --- Whole Register Loads/Stores ---
vload_whole_register_instructions = {
    "VL1RE8.V##RISCV": 10,
    "VL1RE16.V##RISCV": 10,
    "VL1RE32.V##RISCV": 10,
    "VL1RE64.V##RISCV": 10,
    "VL2RE8.V##RISCV": 10,
    "VL2RE16.V##RISCV": 10,
    "VL2RE32.V##RISCV": 10,
    "VL2RE64.V##RISCV": 10,
    "VL4RE8.V##RISCV": 10,
    "VL4RE16.V##RISCV": 10,
    "VL4RE32.V##RISCV": 10,
    "VL4RE64.V##RISCV": 10,
    "VL8RE8.V##RISCV": 10,
    "VL8RE16.V##RISCV": 10,
    "VL8RE32.V##RISCV": 10,
    "VL8RE64.V##RISCV": 10,
}

vstore_whole_register_instructions = {
    "VS1R.V##RISCV": 10,
    "VS2R.V##RISCV": 10,
    "VS4R.V##RISCV": 10,
    "VS8R.V##RISCV": 10,
}

# --- Aggregated Load/Store Maps ---
vload_unit_stride_map = InstructionMap("vload_unit_stride_instructions", vload_unit_stride_instructions)
vstore_unit_stride_map = InstructionMap("vstore_unit_stride_instructions", vstore_unit_stride_instructions)
vload_strided_map = InstructionMap("vload_strided_instructions", vload_strided_instructions)
vstore_strided_map = InstructionMap("vstore_strided_instructions", vstore_strided_instructions)
vload_indexed_unordered_map = InstructionMap("vload_indexed_unordered_instructions", vload_indexed_unordered_instructions)
vstore_indexed_unordered_map = InstructionMap("vstore_indexed_unordered_instructions", vstore_indexed_unordered_instructions)
vload_indexed_ordered_map = InstructionMap("vload_indexed_ordered_instructions", vload_indexed_ordered_instructions)
vstore_indexed_ordered_map = InstructionMap("vstore_indexed_ordered_instructions", vstore_indexed_ordered_instructions)
vload_fault_only_first_map = InstructionMap("vload_fault_only_first_instructions", vload_fault_only_first_instructions)
vload_segment_unit_stride_map = InstructionMap("vload_segment_unit_stride_instructions", vload_segment_unit_stride_instructions)
vstore_segment_unit_stride_map = InstructionMap("vstore_segment_unit_stride_instructions", vstore_segment_unit_stride_instructions)
vload_segment_strided_map = InstructionMap("vload_segment_strided_instructions", vload_segment_strided_instructions)
vstore_segment_strided_map = InstructionMap("vstore_segment_strided_instructions", vstore_segment_strided_instructions)
vload_segment_indexed_map = InstructionMap("vload_segment_indexed_instructions", vload_segment_indexed_instructions)
vstore_segment_indexed_map = InstructionMap("vstore_segment_indexed_instructions", vstore_segment_indexed_instructions)
vload_whole_register_map = InstructionMap("vload_whole_register_instructions", vload_whole_register_instructions)
vstore_whole_register_map = InstructionMap("vstore_whole_register_instructions", vstore_whole_register_instructions)

# Merged load/store categories
vload_indexed_instructions = {**vload_indexed_unordered_instructions, **vload_indexed_ordered_instructions}
vstore_indexed_instructions = {**vstore_indexed_unordered_instructions, **vstore_indexed_ordered_instructions}
vload_segment_instructions = {**vload_segment_unit_stride_instructions, **vload_segment_strided_instructions, **vload_segment_indexed_instructions}
vstore_segment_instructions = {**vstore_segment_unit_stride_instructions, **vstore_segment_strided_instructions, **vstore_segment_indexed_instructions}
vload_instructions = {**vload_unit_stride_instructions, **vload_strided_instructions, **vload_indexed_instructions, **vload_fault_only_first_instructions, **vload_segment_instructions, **vload_whole_register_instructions}
vstore_instructions = {**vstore_unit_stride_instructions, **vstore_strided_instructions, **vstore_indexed_instructions, **vstore_segment_instructions, **vstore_whole_register_instructions}
vloadstore_instructions = {**vload_instructions, **vstore_instructions}

vload_indexed_map = InstructionMap("vload_indexed_instructions", vload_indexed_instructions)
vstore_indexed_map = InstructionMap("vstore_indexed_instructions", vstore_indexed_instructions)
vload_segment_map = InstructionMap("vload_segment_instructions", vload_segment_instructions)
vstore_segment_map = InstructionMap("vstore_segment_instructions", vstore_segment_instructions)
vload_map = InstructionMap("vload_instructions", vload_instructions)
vstore_map = InstructionMap("vstore_instructions", vstore_instructions)
vloadstore_map = InstructionMap("vloadstore_instructions", vloadstore_instructions)


# ============================================================================
# Vector Integer Arithmetic Instructions (Section 11)
# ============================================================================

# --- Single-Width Integer Add/Subtract (11.1) ---
vinteger_add_sub_vv_instructions = {
    "VADD.VV##RISCV": 10,
    "VSUB.VV##RISCV": 10,
}

vinteger_add_sub_vx_instructions = {
    "VADD.VX##RISCV": 10,
    "VSUB.VX##RISCV": 10,
    "VRSUB.VX##RISCV": 10,
}

vinteger_add_sub_vi_instructions = {
    "VADD.VI##RISCV": 10,
    "VRSUB.VI##RISCV": 10,
}

vinteger_add_sub_instructions = {**vinteger_add_sub_vv_instructions, **vinteger_add_sub_vx_instructions, **vinteger_add_sub_vi_instructions}

# --- Widening Integer Add/Subtract (11.2) ---
vinteger_widen_add_sub_vv_instructions = {
    "VWADD.VV##RISCV": 10,
    "VWADDU.VV##RISCV": 10,
    "VWSUB.VV##RISCV": 10,
    "VWSUBU.VV##RISCV": 10,
}

vinteger_widen_add_sub_vx_instructions = {
    "VWADD.VX##RISCV": 10,
    "VWADDU.VX##RISCV": 10,
    "VWSUB.VX##RISCV": 10,
    "VWSUBU.VX##RISCV": 10,
}

vinteger_widen_add_sub_wv_instructions = {
    "VWADD.WV##RISCV": 10,
    "VWADDU.WV##RISCV": 10,
    "VWSUB.WV##RISCV": 10,
    "VWSUBU.WV##RISCV": 10,
}

vinteger_widen_add_sub_wx_instructions = {
    "VWADD.WX##RISCV": 10,
    "VWADDU.WX##RISCV": 10,
    "VWSUB.WX##RISCV": 10,
    "VWSUBU.WX##RISCV": 10,
}

vinteger_widen_add_sub_instructions = {
    **vinteger_widen_add_sub_vv_instructions,
    **vinteger_widen_add_sub_vx_instructions,
    **vinteger_widen_add_sub_wv_instructions,
    **vinteger_widen_add_sub_wx_instructions,
}

# --- Integer Extension (11.3) ---
vinteger_extension_instructions = {
    "VZEXT.VF2##RISCV": 10,
    "VZEXT.VF4##RISCV": 10,
    "VZEXT.VF8##RISCV": 10,
    "VSEXT.VF2##RISCV": 10,
    "VSEXT.VF4##RISCV": 10,
    "VSEXT.VF8##RISCV": 10,
}

# --- Integer Add-with-Carry / Subtract-with-Borrow (11.4) ---
vinteger_adc_sbc_vv_instructions = {
    "VADC.VV##RISCV": 10,  # alias: VADC.VVM
    "VMADC.VV##RISCV": 10,  # alias: VMADC.VVM, VMADC.VV
    "VSBC.VV##RISCV": 10,  # alias: VSBC.VVM
    "VMSBC.VV##RISCV": 10,  # alias: VMSBC.VVM, VMSBC.VV
}

vinteger_adc_sbc_vx_instructions = {
    "VADC.VX##RISCV": 10,  # alias: VADC.VXM
    "VMADC.VX##RISCV": 10,  # alias: VMADC.VXM, VMADC.VX
    "VSBC.VX##RISCV": 10,  # alias: VSBC.VXM
    "VMSBC.VX##RISCV": 10,  # alias: VMSBC.VXM, VMSBC.VX
}

vinteger_adc_sbc_vi_instructions = {
    "VADC.VI##RISCV": 10,  # alias: VADC.VIM
    "VMADC.VI##RISCV": 10,  # alias: VMADC.VIM, VMADC.VI
}

vinteger_adc_sbc_instructions = {**vinteger_adc_sbc_vv_instructions, **vinteger_adc_sbc_vx_instructions, **vinteger_adc_sbc_vi_instructions}

# --- Bitwise Logical Instructions (11.5) ---
vinteger_logic_vv_instructions = {
    "VAND.VV##RISCV": 10,
    "VOR.VV##RISCV": 10,
    "VXOR.VV##RISCV": 10,
}

vinteger_logic_vx_instructions = {
    "VAND.VX##RISCV": 10,
    "VOR.VX##RISCV": 10,
    "VXOR.VX##RISCV": 10,
}

vinteger_logic_vi_instructions = {
    "VAND.VI##RISCV": 10,
    "VOR.VI##RISCV": 10,
    "VXOR.VI##RISCV": 10,
}

vinteger_logic_instructions = {**vinteger_logic_vv_instructions, **vinteger_logic_vx_instructions, **vinteger_logic_vi_instructions}

# --- Single-Width Shift Instructions (11.6) ---
vinteger_shift_vv_instructions = {
    "VSLL.VV##RISCV": 10,
    "VSRL.VV##RISCV": 10,
    "VSRA.VV##RISCV": 10,
}

vinteger_shift_vx_instructions = {
    "VSLL.VX##RISCV": 10,
    "VSRL.VX##RISCV": 10,
    "VSRA.VX##RISCV": 10,
}

vinteger_shift_vi_instructions = {
    "VSLL.VI##RISCV": 10,
    "VSRL.VI##RISCV": 10,
    "VSRA.VI##RISCV": 10,
}

vinteger_shift_instructions = {**vinteger_shift_vv_instructions, **vinteger_shift_vx_instructions, **vinteger_shift_vi_instructions}

# --- Narrowing Integer Right Shift Instructions (11.7) ---
vinteger_narrow_shift_wv_instructions = {
    "VNSRL.WV##RISCV": 10,
    "VNSRA.WV##RISCV": 10,
}

vinteger_narrow_shift_wx_instructions = {
    "VNSRL.WX##RISCV": 10,
    "VNSRA.WX##RISCV": 10,
}

vinteger_narrow_shift_wi_instructions = {
    "VNSRL.WI##RISCV": 10,
    "VNSRA.WI##RISCV": 10,
}

vinteger_narrow_shift_instructions = {**vinteger_narrow_shift_wv_instructions, **vinteger_narrow_shift_wx_instructions, **vinteger_narrow_shift_wi_instructions}

# --- Integer Compare Instructions (11.8) ---
vinteger_compare_vv_instructions = {
    "VMSEQ.VV##RISCV": 10,
    "VMSNE.VV##RISCV": 10,
    "VMSLTU.VV##RISCV": 10,
    "VMSLT.VV##RISCV": 10,
    "VMSLEU.VV##RISCV": 10,
    "VMSLE.VV##RISCV": 10,
}

vinteger_compare_vx_instructions = {
    "VMSEQ.VX##RISCV": 10,
    "VMSNE.VX##RISCV": 10,
    "VMSLTU.VX##RISCV": 10,
    "VMSLT.VX##RISCV": 10,
    "VMSLEU.VX##RISCV": 10,
    "VMSLE.VX##RISCV": 10,
    "VMSGTU.VX##RISCV": 10,
    "VMSGT.VX##RISCV": 10,
}

# Note: VMSLTU and VMSLT do not have VI forms (no unsigned compare with signed immediate)
vinteger_compare_vi_instructions = {
    "VMSEQ.VI##RISCV": 10,
    "VMSNE.VI##RISCV": 10,
    "VMSLEU.VI##RISCV": 10,
    "VMSLE.VI##RISCV": 10,
    "VMSGTU.VI##RISCV": 10,
    "VMSGT.VI##RISCV": 10,
}

vinteger_compare_instructions = {**vinteger_compare_vv_instructions, **vinteger_compare_vx_instructions, **vinteger_compare_vi_instructions}

# --- Integer Min/Max Instructions (11.9) ---
vinteger_minmax_vv_instructions = {
    "VMINU.VV##RISCV": 10,
    "VMIN.VV##RISCV": 10,
    "VMAXU.VV##RISCV": 10,
    "VMAX.VV##RISCV": 10,
}

vinteger_minmax_vx_instructions = {
    "VMINU.VX##RISCV": 10,
    "VMIN.VX##RISCV": 10,
    "VMAXU.VX##RISCV": 10,
    "VMAX.VX##RISCV": 10,
}

vinteger_minmax_instructions = {**vinteger_minmax_vv_instructions, **vinteger_minmax_vx_instructions}

# --- Single-Width Integer Multiply Instructions (11.10) ---
vinteger_multiply_vv_instructions = {
    "VMUL.VV##RISCV": 10,
    "VMULH.VV##RISCV": 10,
    "VMULHU.VV##RISCV": 10,
    "VMULHSU.VV##RISCV": 10,
}

vinteger_multiply_vx_instructions = {
    "VMUL.VX##RISCV": 10,
    "VMULH.VX##RISCV": 10,
    "VMULHU.VX##RISCV": 10,
    "VMULHSU.VX##RISCV": 10,
}

vinteger_multiply_instructions = {**vinteger_multiply_vv_instructions, **vinteger_multiply_vx_instructions}

# --- Integer Divide Instructions (11.11) ---
vinteger_divide_vv_instructions = {
    "VDIVU.VV##RISCV": 10,
    "VDIV.VV##RISCV": 10,
    "VREMU.VV##RISCV": 10,
    "VREM.VV##RISCV": 10,
}

vinteger_divide_vx_instructions = {
    "VDIVU.VX##RISCV": 10,
    "VDIV.VX##RISCV": 10,
    "VREMU.VX##RISCV": 10,
    "VREM.VX##RISCV": 10,
}

vinteger_divide_instructions = {**vinteger_divide_vv_instructions, **vinteger_divide_vx_instructions}

# --- Widening Integer Multiply Instructions (11.12) ---
vinteger_widen_multiply_vv_instructions = {
    "VWMUL.VV##RISCV": 10,
    "VWMULU.VV##RISCV": 10,
    "VWMULSU.VV##RISCV": 10,
}

vinteger_widen_multiply_vx_instructions = {
    "VWMUL.VX##RISCV": 10,
    "VWMULU.VX##RISCV": 10,
    "VWMULSU.VX##RISCV": 10,
}

vinteger_widen_multiply_instructions = {**vinteger_widen_multiply_vv_instructions, **vinteger_widen_multiply_vx_instructions}

# --- Single-Width Integer Multiply-Add Instructions (11.13) ---
vinteger_macc_vv_instructions = {
    "VMACC.VV##RISCV": 10,
    "VNMSAC.VV##RISCV": 10,
    "VMADD.VV##RISCV": 10,
    "VNMSUB.VV##RISCV": 10,
}

vinteger_macc_vx_instructions = {
    "VMACC.VX##RISCV": 10,
    "VNMSAC.VX##RISCV": 10,
    "VMADD.VX##RISCV": 10,
    "VNMSUB.VX##RISCV": 10,
}

vinteger_macc_instructions = {**vinteger_macc_vv_instructions, **vinteger_macc_vx_instructions}

# --- Widening Integer Multiply-Add Instructions (11.14) ---
vinteger_widen_macc_vv_instructions = {
    "VWMACCU.VV##RISCV": 10,
    "VWMACC.VV##RISCV": 10,
    "VWMACCSU.VV##RISCV": 10,
}

vinteger_widen_macc_vx_instructions = {
    "VWMACCU.VX##RISCV": 10,
    "VWMACC.VX##RISCV": 10,
    "VWMACCSU.VX##RISCV": 10,
    "VWMACCUS.VX##RISCV": 10,
}

vinteger_widen_macc_instructions = {**vinteger_widen_macc_vv_instructions, **vinteger_widen_macc_vx_instructions}

# --- Integer Merge/Move Instructions (11.15, 11.16) ---
vinteger_merge_move_vv_instructions = {
    "VMERGE.VV##RISCV": 10,  # alias: VMERGE.VVM
    "VMV.V.V##RISCV": 10,
}

vinteger_merge_move_vx_instructions = {
    "VMERGE.VX##RISCV": 10,  # alias: VMERGE.VXM
    "VMV.V.X##RISCV": 10,
}

vinteger_merge_move_vi_instructions = {
    "VMERGE.VI##RISCV": 10,  # alias: VMERGE.VIM
    "VMV.V.I##RISCV": 10,
}

vinteger_merge_move_instructions = {**vinteger_merge_move_vv_instructions, **vinteger_merge_move_vx_instructions, **vinteger_merge_move_vi_instructions}

# --- Aggregated Integer Instruction Categories ---
vinteger_vv_instructions = {
    **vinteger_add_sub_vv_instructions,
    **vinteger_widen_add_sub_vv_instructions,
    **vinteger_adc_sbc_vv_instructions,
    **vinteger_logic_vv_instructions,
    **vinteger_shift_vv_instructions,
    **vinteger_compare_vv_instructions,
    **vinteger_minmax_vv_instructions,
    **vinteger_multiply_vv_instructions,
    **vinteger_divide_vv_instructions,
    **vinteger_widen_multiply_vv_instructions,
    **vinteger_macc_vv_instructions,
    **vinteger_widen_macc_vv_instructions,
    **vinteger_merge_move_vv_instructions,
}

vinteger_vx_instructions = {
    **vinteger_add_sub_vx_instructions,
    **vinteger_widen_add_sub_vx_instructions,
    **vinteger_adc_sbc_vx_instructions,
    **vinteger_logic_vx_instructions,
    **vinteger_shift_vx_instructions,
    **vinteger_compare_vx_instructions,
    **vinteger_minmax_vx_instructions,
    **vinteger_multiply_vx_instructions,
    **vinteger_divide_vx_instructions,
    **vinteger_widen_multiply_vx_instructions,
    **vinteger_macc_vx_instructions,
    **vinteger_widen_macc_vx_instructions,
    **vinteger_merge_move_vx_instructions,
}

vinteger_vi_instructions = {
    **vinteger_add_sub_vi_instructions,
    **vinteger_adc_sbc_vi_instructions,
    **vinteger_logic_vi_instructions,
    **vinteger_shift_vi_instructions,
    **vinteger_compare_vi_instructions,
    **vinteger_merge_move_vi_instructions,
}

vinteger_widen_instructions = {
    **vinteger_widen_add_sub_instructions,
    **vinteger_widen_multiply_instructions,
    **vinteger_widen_macc_instructions,
}

vinteger_narrow_instructions = {
    **vinteger_narrow_shift_instructions,
}

vinteger_scalar_instructions = {
    **vinteger_vx_instructions,
    **vinteger_widen_add_sub_wv_instructions,
    **vinteger_widen_add_sub_wx_instructions,
    **vinteger_narrow_shift_wx_instructions,
}

vinteger_instructions = {
    **vinteger_add_sub_instructions,
    **vinteger_widen_add_sub_instructions,
    **vinteger_extension_instructions,
    **vinteger_adc_sbc_instructions,
    **vinteger_logic_instructions,
    **vinteger_shift_instructions,
    **vinteger_narrow_shift_instructions,
    **vinteger_compare_instructions,
    **vinteger_minmax_instructions,
    **vinteger_multiply_instructions,
    **vinteger_divide_instructions,
    **vinteger_widen_multiply_instructions,
    **vinteger_macc_instructions,
    **vinteger_widen_macc_instructions,
    **vinteger_merge_move_instructions,
}

# Maps
vinteger_add_sub_map = InstructionMap("vinteger_add_sub_instructions", vinteger_add_sub_instructions)
vinteger_widen_add_sub_map = InstructionMap("vinteger_widen_add_sub_instructions", vinteger_widen_add_sub_instructions)
vinteger_extension_map = InstructionMap("vinteger_extension_instructions", vinteger_extension_instructions)
vinteger_adc_sbc_map = InstructionMap("vinteger_adc_sbc_instructions", vinteger_adc_sbc_instructions)
vinteger_logic_map = InstructionMap("vinteger_logic_instructions", vinteger_logic_instructions)
vinteger_shift_map = InstructionMap("vinteger_shift_instructions", vinteger_shift_instructions)
vinteger_narrow_shift_map = InstructionMap("vinteger_narrow_shift_instructions", vinteger_narrow_shift_instructions)
vinteger_compare_map = InstructionMap("vinteger_compare_instructions", vinteger_compare_instructions)
vinteger_minmax_map = InstructionMap("vinteger_minmax_instructions", vinteger_minmax_instructions)
vinteger_multiply_map = InstructionMap("vinteger_multiply_instructions", vinteger_multiply_instructions)
vinteger_divide_map = InstructionMap("vinteger_divide_instructions", vinteger_divide_instructions)
vinteger_widen_multiply_map = InstructionMap("vinteger_widen_multiply_instructions", vinteger_widen_multiply_instructions)
vinteger_macc_map = InstructionMap("vinteger_macc_instructions", vinteger_macc_instructions)
vinteger_widen_macc_map = InstructionMap("vinteger_widen_macc_instructions", vinteger_widen_macc_instructions)
vinteger_merge_move_map = InstructionMap("vinteger_merge_move_instructions", vinteger_merge_move_instructions)
vinteger_vv_map = InstructionMap("vinteger_vv_instructions", vinteger_vv_instructions)
vinteger_vx_map = InstructionMap("vinteger_vx_instructions", vinteger_vx_instructions)
vinteger_vi_map = InstructionMap("vinteger_vi_instructions", vinteger_vi_instructions)
vinteger_widen_map = InstructionMap("vinteger_widen_instructions", vinteger_widen_instructions)
vinteger_narrow_map = InstructionMap("vinteger_narrow_instructions", vinteger_narrow_instructions)
vinteger_scalar_map = InstructionMap("vinteger_scalar_instructions", vinteger_scalar_instructions)
vinteger_map = InstructionMap("vinteger_instructions", vinteger_instructions)


# ============================================================================
# Vector Fixed-Point Arithmetic Instructions (Section 12)
# ============================================================================

# --- Saturating Add/Subtract (12.1) ---
vfixed_saturating_add_sub_vv_instructions = {
    "VSADDU.VV##RISCV": 10,
    "VSADD.VV##RISCV": 10,
    "VSSUBU.VV##RISCV": 10,
    "VSSUB.VV##RISCV": 10,
}

vfixed_saturating_add_sub_vx_instructions = {
    "VSADDU.VX##RISCV": 10,
    "VSADD.VX##RISCV": 10,
    "VSSUBU.VX##RISCV": 10,
    "VSSUB.VX##RISCV": 10,
}

# Note: VSSUBU and VSSUB do not have VI forms
vfixed_saturating_add_vi_instructions = {
    "VSADDU.VI##RISCV": 10,
    "VSADD.VI##RISCV": 10,
}

vfixed_saturating_add_sub_instructions = {
    **vfixed_saturating_add_sub_vv_instructions,
    **vfixed_saturating_add_sub_vx_instructions,
    **vfixed_saturating_add_vi_instructions,
}

# --- Averaging Add/Subtract (12.2) ---
vfixed_averaging_add_sub_vv_instructions = {
    "VAADDU.VV##RISCV": 10,
    "VAADD.VV##RISCV": 10,
    "VASUBU.VV##RISCV": 10,
    "VASUB.VV##RISCV": 10,
}

vfixed_averaging_add_sub_vx_instructions = {
    "VAADDU.VX##RISCV": 10,
    "VAADD.VX##RISCV": 10,
    "VASUBU.VX##RISCV": 10,
    "VASUB.VX##RISCV": 10,
}

vfixed_averaging_add_sub_instructions = {
    **vfixed_averaging_add_sub_vv_instructions,
    **vfixed_averaging_add_sub_vx_instructions,
}

# --- Fractional Multiply with Rounding and Saturation (12.3) ---
vfixed_smul_vv_instructions = {
    "VSMUL.VV##RISCV": 10,
}

vfixed_smul_vx_instructions = {
    "VSMUL.VX##RISCV": 10,
}

vfixed_smul_instructions = {**vfixed_smul_vv_instructions, **vfixed_smul_vx_instructions}

# --- Scaling Shift Instructions (12.4) ---
vfixed_scaling_shift_vv_instructions = {
    "VSSRL.VV##RISCV": 10,
    "VSSRA.VV##RISCV": 10,
}

vfixed_scaling_shift_vx_instructions = {
    "VSSRL.VX##RISCV": 10,
    "VSSRA.VX##RISCV": 10,
}

vfixed_scaling_shift_vi_instructions = {
    "VSSRL.VI##RISCV": 10,
    "VSSRA.VI##RISCV": 10,
}

vfixed_scaling_shift_instructions = {
    **vfixed_scaling_shift_vv_instructions,
    **vfixed_scaling_shift_vx_instructions,
    **vfixed_scaling_shift_vi_instructions,
}

# --- Narrowing Fixed-Point Clip Instructions (12.5) ---
vfixed_narrow_clip_wv_instructions = {
    "VNCLIPU.WV##RISCV": 10,
    "VNCLIP.WV##RISCV": 10,
}

vfixed_narrow_clip_wx_instructions = {
    "VNCLIPU.WX##RISCV": 10,
    "VNCLIP.WX##RISCV": 10,
}

vfixed_narrow_clip_wi_instructions = {
    "VNCLIPU.WI##RISCV": 10,
    "VNCLIP.WI##RISCV": 10,
}

vfixed_narrow_clip_instructions = {
    **vfixed_narrow_clip_wv_instructions,
    **vfixed_narrow_clip_wx_instructions,
    **vfixed_narrow_clip_wi_instructions,
}

# --- Aggregated Fixed-Point Categories ---
vfixed_vv_instructions = {
    **vfixed_saturating_add_sub_vv_instructions,
    **vfixed_averaging_add_sub_vv_instructions,
    **vfixed_smul_vv_instructions,
    **vfixed_scaling_shift_vv_instructions,
}

vfixed_vx_instructions = {
    **vfixed_saturating_add_sub_vx_instructions,
    **vfixed_averaging_add_sub_vx_instructions,
    **vfixed_smul_vx_instructions,
    **vfixed_scaling_shift_vx_instructions,
}

vfixed_vi_instructions = {
    **vfixed_saturating_add_vi_instructions,
    **vfixed_scaling_shift_vi_instructions,
}

vfixed_narrow_instructions = {
    **vfixed_narrow_clip_instructions,
}

vfixed_scalar_instructions = {
    **vfixed_vx_instructions,
    **vfixed_narrow_clip_wx_instructions,
}

vfixed_point_instructions = {
    **vfixed_saturating_add_sub_instructions,
    **vfixed_averaging_add_sub_instructions,
    **vfixed_smul_instructions,
    **vfixed_scaling_shift_instructions,
    **vfixed_narrow_clip_instructions,
}

# Maps
vfixed_saturating_add_sub_map = InstructionMap("vfixed_saturating_add_sub_instructions", vfixed_saturating_add_sub_instructions)
vfixed_averaging_add_sub_map = InstructionMap("vfixed_averaging_add_sub_instructions", vfixed_averaging_add_sub_instructions)
vfixed_smul_map = InstructionMap("vfixed_smul_instructions", vfixed_smul_instructions)
vfixed_scaling_shift_map = InstructionMap("vfixed_scaling_shift_instructions", vfixed_scaling_shift_instructions)
vfixed_narrow_clip_map = InstructionMap("vfixed_narrow_clip_instructions", vfixed_narrow_clip_instructions)
vfixed_vv_map = InstructionMap("vfixed_vv_instructions", vfixed_vv_instructions)
vfixed_vx_map = InstructionMap("vfixed_vx_instructions", vfixed_vx_instructions)
vfixed_vi_map = InstructionMap("vfixed_vi_instructions", vfixed_vi_instructions)
vfixed_narrow_map = InstructionMap("vfixed_narrow_instructions", vfixed_narrow_instructions)
vfixed_scalar_map = InstructionMap("vfixed_scalar_instructions", vfixed_scalar_instructions)
vfixed_point_map = InstructionMap("vfixed_point_instructions", vfixed_point_instructions)


# ============================================================================
# Vector Floating-Point Instructions (Section 13)
# ============================================================================

# --- Single-Width FP Add/Subtract (13.2) ---
vfloat_add_sub_vv_instructions = {
    "VFADD.VV##RISCV": 10,
    "VFSUB.VV##RISCV": 10,
}

vfloat_add_sub_vf_instructions = {
    "VFADD.VF##RISCV": 10,
    "VFSUB.VF##RISCV": 10,
    "VFRSUB.VF##RISCV": 10,
}

vfloat_add_sub_instructions = {**vfloat_add_sub_vv_instructions, **vfloat_add_sub_vf_instructions}

# --- Widening FP Add/Subtract (13.3) ---
vfloat_widen_add_sub_vv_instructions = {
    "VFWADD.VV##RISCV": 10,
    "VFWSUB.VV##RISCV": 10,
}

vfloat_widen_add_sub_vf_instructions = {
    "VFWADD.VF##RISCV": 10,
    "VFWSUB.VF##RISCV": 10,
}

vfloat_widen_add_sub_wv_instructions = {
    "VFWADD.WV##RISCV": 10,
    "VFWSUB.WV##RISCV": 10,
}

vfloat_widen_add_sub_wf_instructions = {
    "VFWADD.WF##RISCV": 10,
    "VFWSUB.WF##RISCV": 10,
}

vfloat_widen_add_sub_instructions = {
    **vfloat_widen_add_sub_vv_instructions,
    **vfloat_widen_add_sub_vf_instructions,
    **vfloat_widen_add_sub_wv_instructions,
    **vfloat_widen_add_sub_wf_instructions,
}

# --- Single-Width FP Multiply/Divide (13.4) ---
vfloat_mul_div_vv_instructions = {
    "VFMUL.VV##RISCV": 10,
    "VFDIV.VV##RISCV": 10,
}

vfloat_mul_div_vf_instructions = {
    "VFMUL.VF##RISCV": 10,
    "VFDIV.VF##RISCV": 10,
    "VFRDIV.VF##RISCV": 10,
}

vfloat_mul_div_instructions = {**vfloat_mul_div_vv_instructions, **vfloat_mul_div_vf_instructions}

# --- Widening FP Multiply (13.5) ---
vfloat_widen_mul_vv_instructions = {
    "VFWMUL.VV##RISCV": 10,
}

vfloat_widen_mul_vf_instructions = {
    "VFWMUL.VF##RISCV": 10,
}

vfloat_widen_mul_instructions = {**vfloat_widen_mul_vv_instructions, **vfloat_widen_mul_vf_instructions}

# --- Single-Width FP Fused Multiply-Add (13.6) ---
vfloat_fma_vv_instructions = {
    "VFMACC.VV##RISCV": 10,
    "VFNMACC.VV##RISCV": 10,
    "VFMSAC.VV##RISCV": 10,
    "VFNMSAC.VV##RISCV": 10,
    "VFMADD.VV##RISCV": 10,
    "VFNMADD.VV##RISCV": 10,
    "VFMSUB.VV##RISCV": 10,
    "VFNMSUB.VV##RISCV": 10,
}

vfloat_fma_vf_instructions = {
    "VFMACC.VF##RISCV": 10,
    "VFNMACC.VF##RISCV": 10,
    "VFMSAC.VF##RISCV": 10,
    "VFNMSAC.VF##RISCV": 10,
    "VFMADD.VF##RISCV": 10,
    "VFNMADD.VF##RISCV": 10,
    "VFMSUB.VF##RISCV": 10,
    "VFNMSUB.VF##RISCV": 10,
}

vfloat_fma_instructions = {**vfloat_fma_vv_instructions, **vfloat_fma_vf_instructions}

# --- Widening FP Fused Multiply-Add (13.7) ---
vfloat_widen_fma_vv_instructions = {
    "VFWMACC.VV##RISCV": 10,
    "VFWNMACC.VV##RISCV": 10,
    "VFWMSAC.VV##RISCV": 10,
    "VFWNMSAC.VV##RISCV": 10,
}

vfloat_widen_fma_vf_instructions = {
    "VFWMACC.VF##RISCV": 10,
    "VFWNMACC.VF##RISCV": 10,
    "VFWMSAC.VF##RISCV": 10,
    "VFWNMSAC.VF##RISCV": 10,
}

vfloat_widen_fma_instructions = {**vfloat_widen_fma_vv_instructions, **vfloat_widen_fma_vf_instructions}

# --- FP Square-Root and Reciprocal (13.8, 13.9, 13.10) ---
vfloat_sqrt_recip_instructions = {
    "VFSQRT.V##RISCV": 10,
    "VFRSQRT7.V##RISCV": 10,
    "VFREC7.V##RISCV": 10,
}

# --- FP MIN/MAX (13.11) ---
vfloat_minmax_vv_instructions = {
    "VFMIN.VV##RISCV": 10,
    "VFMAX.VV##RISCV": 10,
}

vfloat_minmax_vf_instructions = {
    "VFMIN.VF##RISCV": 10,
    "VFMAX.VF##RISCV": 10,
}

vfloat_minmax_instructions = {**vfloat_minmax_vv_instructions, **vfloat_minmax_vf_instructions}

# --- FP Sign-Injection (13.12) ---
vfloat_sign_inject_vv_instructions = {
    "VFSGNJ.VV##RISCV": 10,
    "VFSGNJN.VV##RISCV": 10,
    "VFSGNJX.VV##RISCV": 10,
}

vfloat_sign_inject_vf_instructions = {
    "VFSGNJ.VF##RISCV": 10,
    "VFSGNJN.VF##RISCV": 10,
    "VFSGNJX.VF##RISCV": 10,
}

vfloat_sign_inject_instructions = {**vfloat_sign_inject_vv_instructions, **vfloat_sign_inject_vf_instructions}

# --- FP Compare (13.13) ---
vfloat_compare_vv_instructions = {
    "VMFEQ.VV##RISCV": 10,
    "VMFNE.VV##RISCV": 10,
    "VMFLT.VV##RISCV": 10,
    "VMFLE.VV##RISCV": 10,
}

vfloat_compare_vf_instructions = {
    "VMFEQ.VF##RISCV": 10,
    "VMFNE.VF##RISCV": 10,
    "VMFLT.VF##RISCV": 10,
    "VMFLE.VF##RISCV": 10,
    "VMFGT.VF##RISCV": 10,
    "VMFGE.VF##RISCV": 10,
}

vfloat_compare_instructions = {**vfloat_compare_vv_instructions, **vfloat_compare_vf_instructions}

# --- FP Classify (13.14) ---
vfloat_classify_instructions = {
    "VFCLASS.V##RISCV": 10,
}

# --- FP Merge/Move (13.15, 13.16) ---
vfloat_merge_move_vf_instructions = {
    "VFMERGE.VFM##RISCV": 10,
    "VFMV.V.F##RISCV": 10,
}

vfloat_merge_move_instructions = {**vfloat_merge_move_vf_instructions}

# --- FP Type Conversions (13.17, 13.18, 13.19) ---
vfloat_cvt_single_width_instructions = {
    "VFCVT.XU.F.V##RISCV": 10,
    "VFCVT.X.F.V##RISCV": 10,
    "VFCVT.RTZ.XU.F.V##RISCV": 10,
    "VFCVT.RTZ.X.F.V##RISCV": 10,
    "VFCVT.F.XU.V##RISCV": 10,
    "VFCVT.F.X.V##RISCV": 10,
}

vfloat_cvt_widen_instructions = {
    "VFWCVT.XU.F.V##RISCV": 10,
    "VFWCVT.X.F.V##RISCV": 10,
    "VFWCVT.RTZ.XU.F.V##RISCV": 10,
    "VFWCVT.RTZ.X.F.V##RISCV": 10,
    "VFWCVT.F.XU.V##RISCV": 10,
    "VFWCVT.F.X.V##RISCV": 10,
    "VFWCVT.F.F.V##RISCV": 10,
}

vfloat_cvt_narrow_instructions = {
    "VFNCVT.XU.F.W##RISCV": 10,
    "VFNCVT.X.F.W##RISCV": 10,
    "VFNCVT.RTZ.XU.F.W##RISCV": 10,
    "VFNCVT.RTZ.X.F.W##RISCV": 10,
    "VFNCVT.F.XU.W##RISCV": 10,
    "VFNCVT.F.X.W##RISCV": 10,
    "VFNCVT.F.F.W##RISCV": 10,
    "VFNCVT.ROD.F.F.W##RISCV": 10,
}

vfloat_cvt_instructions = {
    **vfloat_cvt_single_width_instructions,
    **vfloat_cvt_widen_instructions,
    **vfloat_cvt_narrow_instructions,
}

# --- Aggregated Floating-Point Categories ---
vfloat_vv_instructions = {
    **vfloat_add_sub_vv_instructions,
    **vfloat_widen_add_sub_vv_instructions,
    **vfloat_mul_div_vv_instructions,
    **vfloat_widen_mul_vv_instructions,
    **vfloat_fma_vv_instructions,
    **vfloat_widen_fma_vv_instructions,
    **vfloat_minmax_vv_instructions,
    **vfloat_sign_inject_vv_instructions,
    **vfloat_compare_vv_instructions,
}

vfloat_vf_instructions = {
    **vfloat_add_sub_vf_instructions,
    **vfloat_widen_add_sub_vf_instructions,
    **vfloat_mul_div_vf_instructions,
    **vfloat_widen_mul_vf_instructions,
    **vfloat_fma_vf_instructions,
    **vfloat_widen_fma_vf_instructions,
    **vfloat_minmax_vf_instructions,
    **vfloat_sign_inject_vf_instructions,
    **vfloat_compare_vf_instructions,
    **vfloat_merge_move_vf_instructions,
}

vfloat_widen_instructions = {
    **vfloat_widen_add_sub_instructions,
    **vfloat_widen_mul_instructions,
    **vfloat_widen_fma_instructions,
    **vfloat_cvt_widen_instructions,
}

vfloat_narrow_instructions = {
    **vfloat_cvt_narrow_instructions,
}

vfloat_scalar_instructions = {
    **vfloat_vf_instructions,
    **vfloat_widen_add_sub_wf_instructions,
}

vfloating_point_instructions = {
    **vfloat_add_sub_instructions,
    **vfloat_widen_add_sub_instructions,
    **vfloat_mul_div_instructions,
    **vfloat_widen_mul_instructions,
    **vfloat_fma_instructions,
    **vfloat_widen_fma_instructions,
    **vfloat_sqrt_recip_instructions,
    **vfloat_minmax_instructions,
    **vfloat_sign_inject_instructions,
    **vfloat_compare_instructions,
    **vfloat_classify_instructions,
    **vfloat_merge_move_instructions,
    **vfloat_cvt_instructions,
}

# Maps
vfloat_add_sub_map = InstructionMap("vfloat_add_sub_instructions", vfloat_add_sub_instructions)
vfloat_widen_add_sub_map = InstructionMap("vfloat_widen_add_sub_instructions", vfloat_widen_add_sub_instructions)
vfloat_mul_div_map = InstructionMap("vfloat_mul_div_instructions", vfloat_mul_div_instructions)
vfloat_widen_mul_map = InstructionMap("vfloat_widen_mul_instructions", vfloat_widen_mul_instructions)
vfloat_fma_map = InstructionMap("vfloat_fma_instructions", vfloat_fma_instructions)
vfloat_widen_fma_map = InstructionMap("vfloat_widen_fma_instructions", vfloat_widen_fma_instructions)
vfloat_sqrt_recip_map = InstructionMap("vfloat_sqrt_recip_instructions", vfloat_sqrt_recip_instructions)
vfloat_minmax_map = InstructionMap("vfloat_minmax_instructions", vfloat_minmax_instructions)
vfloat_sign_inject_map = InstructionMap("vfloat_sign_inject_instructions", vfloat_sign_inject_instructions)
vfloat_compare_map = InstructionMap("vfloat_compare_instructions", vfloat_compare_instructions)
vfloat_classify_map = InstructionMap("vfloat_classify_instructions", vfloat_classify_instructions)
vfloat_merge_move_map = InstructionMap("vfloat_merge_move_instructions", vfloat_merge_move_instructions)
vfloat_cvt_map = InstructionMap("vfloat_cvt_instructions", vfloat_cvt_instructions)
vfloat_cvt_widen_map = InstructionMap("vfloat_cvt_widen_instructions", vfloat_cvt_widen_instructions)
vfloat_cvt_narrow_map = InstructionMap("vfloat_cvt_narrow_instructions", vfloat_cvt_narrow_instructions)
vfloat_vv_map = InstructionMap("vfloat_vv_instructions", vfloat_vv_instructions)
vfloat_vf_map = InstructionMap("vfloat_vf_instructions", vfloat_vf_instructions)
vfloat_widen_map = InstructionMap("vfloat_widen_instructions", vfloat_widen_instructions)
vfloat_narrow_map = InstructionMap("vfloat_narrow_instructions", vfloat_narrow_instructions)
vfloat_scalar_map = InstructionMap("vfloat_scalar_instructions", vfloat_scalar_instructions)
vfloating_point_map = InstructionMap("vfloating_point_instructions", vfloating_point_instructions)


# ============================================================================
# Vector Reduction Operations (Section 14)
# ============================================================================

# --- Single-Width Integer Reduction (14.1) ---
vreduce_integer_single_width_instructions = {
    "VREDSUM.VS##RISCV": 10,
    "VREDAND.VS##RISCV": 10,
    "VREDOR.VS##RISCV": 10,
    "VREDXOR.VS##RISCV": 10,
    "VREDMINU.VS##RISCV": 10,
    "VREDMIN.VS##RISCV": 10,
    "VREDMAXU.VS##RISCV": 10,
    "VREDMAX.VS##RISCV": 10,
}

# --- Widening Integer Reduction (14.2) ---
vreduce_integer_widen_instructions = {
    "VWREDSUMU.VS##RISCV": 10,
    "VWREDSUM.VS##RISCV": 10,
}

# --- Single-Width FP Reduction (14.3) ---
# Note: VFREDSUM renamed to VFREDUSUM (U=unordered) in v1.0
vreduce_float_single_width_instructions = {
    "VFREDOSUM.VS##RISCV": 10,  # Ordered sum
    "VFREDUSUM.VS##RISCV": 10,  # Unordered sum (was VFREDSUM)
    "VFREDMIN.VS##RISCV": 10,
    "VFREDMAX.VS##RISCV": 10,
}

# --- Widening FP Reduction (14.4) ---
# Note: VFWREDSUM renamed to VFWREDUSUM (U=unordered) in v1.0
vreduce_float_widen_instructions = {
    "VFWREDOSUM.VS##RISCV": 10,
    "VFWREDUSUM.VS##RISCV": 10,
}

# --- Aggregated Reduction Categories ---
vreduce_integer_instructions = {
    **vreduce_integer_single_width_instructions,
    **vreduce_integer_widen_instructions,
}

vreduce_float_instructions = {
    **vreduce_float_single_width_instructions,
    **vreduce_float_widen_instructions,
}

vreduce_widen_instructions = {
    **vreduce_integer_widen_instructions,
    **vreduce_float_widen_instructions,
}

vreduction_instructions = {
    **vreduce_integer_instructions,
    **vreduce_float_instructions,
}

# Maps
vreduce_integer_single_width_map = InstructionMap("vreduce_integer_single_width_instructions", vreduce_integer_single_width_instructions)
vreduce_integer_widen_map = InstructionMap("vreduce_integer_widen_instructions", vreduce_integer_widen_instructions)
vreduce_float_single_width_map = InstructionMap("vreduce_float_single_width_instructions", vreduce_float_single_width_instructions)
vreduce_float_widen_map = InstructionMap("vreduce_float_widen_instructions", vreduce_float_widen_instructions)
vreduce_integer_map = InstructionMap("vreduce_integer_instructions", vreduce_integer_instructions)
vreduce_float_map = InstructionMap("vreduce_float_instructions", vreduce_float_instructions)
vreduce_widen_map = InstructionMap("vreduce_widen_instructions", vreduce_widen_instructions)
vreduction_map = InstructionMap("vreduction_instructions", vreduction_instructions)


# ============================================================================
# Vector Mask Instructions (Section 15)
# ============================================================================

# --- Mask Logical (15.1) ---
vmask_logical_instructions = {
    "VMAND.MM##RISCV": 10,
    "VMNAND.MM##RISCV": 10,
    "VMANDNOT.MM##RISCV": 10,
    "VMXOR.MM##RISCV": 10,
    "VMOR.MM##RISCV": 10,
    "VMNOR.MM##RISCV": 10,
    "VMORNOT.MM##RISCV": 10,
    "VMXNOR.MM##RISCV": 10,
}

# --- Mask Population Count (15.2) ---
vmask_popc_instructions = {
    "VCPOP.M##RISCV": 10,  # Previously VPOPC.M
}

# --- Mask Find-First-Set (15.3) ---
vmask_first_instructions = {
    "VFIRST.M##RISCV": 10,
}

# --- Mask Set-Before/Including/Only-First (15.4, 15.5, 15.6) ---
vmask_set_instructions = {
    "VMSBF.M##RISCV": 10,
    "VMSIF.M##RISCV": 10,
    "VMSOF.M##RISCV": 10,
}

# --- Mask Iota (15.8) ---
vmask_iota_instructions = {
    "VIOTA.M##RISCV": 10,
}

# --- Vector Element Index (15.9) ---
vmask_vid_instructions = {
    "VID.V##RISCV": 10,
}

# --- Aggregated Mask Categories ---
vmask_instructions = {
    **vmask_logical_instructions,
    **vmask_popc_instructions,
    **vmask_first_instructions,
    **vmask_set_instructions,
    **vmask_iota_instructions,
    **vmask_vid_instructions,
}

# Maps
vmask_logical_map = InstructionMap("vmask_logical_instructions", vmask_logical_instructions)
vmask_popc_map = InstructionMap("vmask_popc_instructions", vmask_popc_instructions)
vmask_first_map = InstructionMap("vmask_first_instructions", vmask_first_instructions)
vmask_set_map = InstructionMap("vmask_set_instructions", vmask_set_instructions)
vmask_iota_map = InstructionMap("vmask_iota_instructions", vmask_iota_instructions)
vmask_vid_map = InstructionMap("vmask_vid_instructions", vmask_vid_instructions)
vmask_map = InstructionMap("vmask_instructions", vmask_instructions)


# ============================================================================
# Vector Permutation Instructions (Section 16)
# ============================================================================

# --- Integer Scalar Move (16.1) ---
vpermute_scalar_move_integer_instructions = {
    "VMV.X.S##RISCV": 10,  # Vector to scalar
    "VMV.S.X##RISCV": 10,  # Scalar to vector
}

# --- FP Scalar Move (16.2) ---
vpermute_scalar_move_float_instructions = {
    "VFMV.F.S##RISCV": 10,  # Vector to scalar
    "VFMV.S.F##RISCV": 10,  # Scalar to vector
}

# --- Slide Instructions (16.3) ---
vpermute_slide_instructions = {
    "VSLIDEUP.VX##RISCV": 10,
    "VSLIDEUP.VI##RISCV": 10,
    "VSLIDEDOWN.VX##RISCV": 10,
    "VSLIDEDOWN.VI##RISCV": 10,
    "VSLIDE1UP.VX##RISCV": 10,
    "VFSLIDE1UP.VF##RISCV": 10,
    "VSLIDE1DOWN.VX##RISCV": 10,
    "VFSLIDE1DOWN.VF##RISCV": 10,
}

# --- Register Gather Instructions (16.4) ---
vpermute_gather_instructions = {
    "VRGATHER.VV##RISCV": 10,
    "VRGATHER.VX##RISCV": 10,
    "VRGATHER.VI##RISCV": 10,
    "VRGATHEREI16.VV##RISCV": 10,
}

# --- Compress Instruction (16.5) ---
vpermute_compress_instructions = {
    "VCOMPRESS.VM##RISCV": 10,
}

# --- Whole Vector Register Move (16.6) ---
vpermute_whole_reg_move_instructions = {
    "VMV1R.V##RISCV": 10,
    "VMV2R.V##RISCV": 10,
    "VMV4R.V##RISCV": 10,
    "VMV8R.V##RISCV": 10,
}

# --- Aggregated Permutation Categories ---
vpermute_scalar_move_instructions = {
    **vpermute_scalar_move_integer_instructions,
    **vpermute_scalar_move_float_instructions,
}

vpermutation_instructions = {
    **vpermute_scalar_move_instructions,
    **vpermute_slide_instructions,
    **vpermute_gather_instructions,
    **vpermute_compress_instructions,
    **vpermute_whole_reg_move_instructions,
}

# Maps
vpermute_scalar_move_integer_map = InstructionMap("vpermute_scalar_move_integer_instructions", vpermute_scalar_move_integer_instructions)
vpermute_scalar_move_float_map = InstructionMap("vpermute_scalar_move_float_instructions", vpermute_scalar_move_float_instructions)
vpermute_scalar_move_map = InstructionMap("vpermute_scalar_move_instructions", vpermute_scalar_move_instructions)
vpermute_slide_map = InstructionMap("vpermute_slide_instructions", vpermute_slide_instructions)
vpermute_gather_map = InstructionMap("vpermute_gather_instructions", vpermute_gather_instructions)
vpermute_compress_map = InstructionMap("vpermute_compress_instructions", vpermute_compress_instructions)
vpermute_whole_reg_move_map = InstructionMap("vpermute_whole_reg_move_instructions", vpermute_whole_reg_move_instructions)
vpermutation_map = InstructionMap("vpermutation_instructions", vpermutation_instructions)


# ============================================================================
# Cross-Category Merged Instruction Sets
# ============================================================================

# All widening instructions (integer + fixed-point + floating-point + reduction)
vector_widen_instructions = {
    **vinteger_widen_instructions,
    **vfloat_widen_instructions,
    **vreduce_widen_instructions,
}
vector_widen_map = InstructionMap("vector_widen_instructions", vector_widen_instructions)

# All narrowing instructions (integer + fixed-point + floating-point)
vector_narrow_instructions = {
    **vinteger_narrow_instructions,
    **vfixed_narrow_instructions,
    **vfloat_narrow_instructions,
}
vector_narrow_map = InstructionMap("vector_narrow_instructions", vector_narrow_instructions)

# All scalar-operand instructions (vx, vf, wx, wf, etc.)
vector_scalar_instructions = {
    **vinteger_scalar_instructions,
    **vfixed_scalar_instructions,
    **vfloat_scalar_instructions,
}
vector_scalar_map = InstructionMap("vector_scalar_instructions", vector_scalar_instructions)

# All arithmetic instructions (integer + fixed-point + floating-point)
vector_arithmetic_instructions = {
    **vinteger_instructions,
    **vfixed_point_instructions,
    **vfloating_point_instructions,
}
vector_arithmetic_map = InstructionMap("vector_arithmetic_instructions", vector_arithmetic_instructions)

# All vector instructions
all_vector_instructions = {
    **vconfig_instructions,
    **vloadstore_instructions,
    **vector_arithmetic_instructions,
    **vreduction_instructions,
    **vmask_instructions,
    **vpermutation_instructions,
}
all_vector_map = InstructionMap("all_vector_instructions", all_vector_instructions)


# ============================================================================
# Backward Compatibility Aliases (for legacy code)
# ============================================================================

# Keep old names for backward compatibility
vinteger_map_legacy = vinteger_map
vpermutation_map_legacy = vpermutation_map
vmask_map_legacy = vmask_map
vreduction_map_legacy = vreduction_map
vfloating_point_map_legacy = vfloating_point_map
vconfig_map_legacy = vconfig_map
vfixed_point_map_legacy = vfixed_point_map
