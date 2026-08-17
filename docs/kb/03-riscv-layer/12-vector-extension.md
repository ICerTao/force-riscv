# Vector Extension (V Extension 1.0)

**Key files:** `riscv/inc/VectorLayoutSetupRISCV.h`, `riscv/src/VectorLayoutSetupRISCV.cc`, `base/inc/VectorElementUpdates.h`
**Key classes:** `VectorLayoutSetupRISCV`, `VectorElementUpdates`

## What It Is

The Vector extension support implements RISC-V V extension 1.0 in the generator. It handles vector register layout, configuration (VLEN, SEW, LMUL), vector instruction generation, and vector memory access patterns (unit-stride, strided, indexed).

## How It Works Internally

### Vector Configuration

Configured via config limits:
```xml
<limit name="MaxPhysicalVectorLen" value="512"/>    <!-- VLEN = 512 bits -->
<limit name="MaxVectorElementWidth" value="64"/>    <!-- up to 64-bit elements -->
```

### Vector Register Layout (VectorLayoutSetupRISCV)

Sets up the vector register file:
- 32 vector registers (v0-v31)
- v0 is the mask register (when masking is enabled)
- Each register width = VLEN (configurable, up to 512 bits)
- Register grouping: SEW * LMUL determines effective register size

### VSETVL Instruction (VsetvlInstruction)

Configures vector state before vector operations:
- **SEW** (Selected Element Width): 8, 16, 32, or 64 bits
- **LMUL** (Length Multiplier): 1, 2, 4, or 8
- **VLMAX** = VLEN / SEW * LMUL
- **AVL** (Application Vector Length): actual number of elements to process
- **VL** (Vector Length): min(AVL, VLMAX)
- **VTA** (Vector Tail Agnostic), **VMA** (Vector Mask Agnostic)

### Vector Operand Types

| Operand | Purpose |
|---------|---------|
| `VectorBaseOffsetLoadStoreOperandRISCV` | Unit-stride: contiguous elements in memory |
| `VectorStridedLoadStoreOperandRISCV` | Strided: fixed offset between elements |
| `VectorIndexedLoadStoreOperandRISCV` | Indexed: each element at a different offset |
| `VectorMaskOperand` | Mask register selection (v0 or no mask) |
| `MultiVectorRegisterOperandRISCV` | Register groups when LMUL > 1 |

### VectorElementUpdates

Tracks per-element updates in vector registers:
```cpp
class VectorElementUpdates {
    // Track which elements of a vector register have been written
    // Used for data dependency tracking and hazard detection
};
```

### Vector Instruction Groups (from vector_tree.py)

```python
vinteger_instructions       # vadd, vsub, vand, vor, vxor, vsll, vsrl, vsra, vmin, vmax, ...
vfloat_instructions         # vfadd, vfsub, vfmul, vfdiv, vfsqrt, vfmin, vfmax, ...
vpermutation_instructions   # vrgather, vcompress, vslideup, vslidedown
vmask_instructions          # vmand, vmnand, vmor, vmxor, vmsbf, vmsif, vmsof
vfixedpoint_instructions    # vsadd, vssub, vaadd, vasub, vsmul, vssra, vnclip
vreduction_instructions     # vredsum, vredand, vredor, vredxor, vredmin, vredmax
vldst_instructions          # vle8, vse8, vlse32, vsse64, vlxei8, vsxei16, ...
```

## How to Use It (Python)

```python
# Generate simple vector math
self.genInstruction("VSETVLI##RISCV")  # Must configure VL first
self.genInstruction("VADD.VV##RISCV")  # Vector add

# Generate vector load
self.genInstruction("VLE32.V##RISCV", {
    "LSTarget": {"base": "x5", "offset": 0}
})

# Pick weighted from vector groups
from DV.riscv.trees.vector_tree import vfloat_instructions
instr = self.pickWeighted(vfloat_instructions)
self.genInstruction(instr)
```

## Related Notes

- [[03-InstructionRISCV]]
- [[04-OperandRISCV]]
- [[../04-python-api/16-csr-trees-and-vector-tree]]
