# OperandRISCV

**Key files:** `riscv/inc/OperandRISCV.h`, `riscv/src/OperandRISCV.cc`, `riscv/inc/RetOperandRISCV.h`, `riscv/src/RetOperandRISCV.cc`
**Key classes:** 15+ RISC-V operand classes

## What It Is

RISC-V-specific operand subclasses that handle ISA-specific operand encoding, selection, and resolution. These extend the base `Operand` types with RISC-V field encoding, register naming, and constraint rules.

## Operand Classes

### Branch Operands

| Class | Use |
|-------|-----|
| `BaseOffsetBranchOperand` | RISC-V branch with base+offset (JALR-style) |
| `ConditionalBranchOperandRISCV` | BEQ/BNE/BLT/BGE/BLTU/BGEU — conditional with PC-relative offset |
| `CompressedConditionalBranchOperandRISCV` | C.BEQZ/C.BNEZ — compressed with 5-bit PC-relative offset |

### Compressed Operands

| Class | Use |
|-------|-----|
| `CompressedRegisterOperandRISCV` | Maps 5-bit GPR encoding (x0-x31) to 3-bit C extension encoding (x8-x15 subset) |

### Vector Operands

| Class | Use |
|-------|-----|
| `VectorMaskOperand` | Vector mask (v0.t) — selects v0 or no mask |
| `VectorBaseOffsetLoadStoreOperandRISCV` | Unit-stride vector load/store (`VLW.V`, `VSW.V`) |
| `VectorStridedLoadStoreOperandRISCV` | Strided vector load/store (`VLSW.V`, `VSSW.V`) |
| `VectorIndexedLoadStoreOperandRISCV` | Indexed vector load/store (`VLXW.V`, `VSXW.V`) |
| `MultiVectorRegisterOperandRISCV` | Vector register groups (LMUL > 1) |
| `VectorIndexRegisterOperand` | Index register for vector indexed ops |

### VSETVL Operands

| Class | Use |
|-------|-----|
| `VsetvlAvlImmediateOperand` | AVL immediate field (5-bit) |
| `VsetvlVtypeImmediateOperand` | VTYPE immediate field (11-bit: SEW+LMUL+VTA+VMA) |
| `VsetvlAvlRegisterOperand` | AVL from register |
| `VsetvlVtypeRegisterOperand` | VTYPE from register |

### Return Operand

| Class | Use |
|-------|-----|
| `RetOperand : RegisterBranchOperand` | JALR x0, ra, 0 — return instruction |

## How They Work

Each operand overrides `Generate()` to apply RISC-V-specific selection rules:

**CompressedRegisterOperandRISCV**: Filters the standard GPR choice tree to only registers in the x8-x15 range (3-bit compressed encoding). Automatically adjusts weights.

**ConditionalBranchOperandRISCV**: Generates a target PC using signed 12-bit immediate offset. The `AddressSolver` finds valid targets within [PC-4KB, PC+4KB].

**VectorMaskOperand**: Selects between v0 (masked) and "no mask" based on weighted choice, respecting the vector instruction's mask encoding format.

## Related Notes

- [[03-InstructionRISCV]]
- [[../02-core-cpp-engine/12-operand-system]]
- [[12-vector-extension]]
