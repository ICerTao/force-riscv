# Operand System

**Key files:** `base/inc/Operand.h`, `base/src/Operand.cc`, `riscv/inc/OperandRISCV.h`, `riscv/inc/RetOperandRISCV.h`
**Key classes:** `Operand` (base), `OperandStructure`, and 20+ subclasses

## What It Is

`Operand` models one field of an instruction — a register, an immediate value, an addressing mode, or a choice value. Each operand follows the same lifecycle as instructions: Initialize → Setup → Generate → Commit. During `Generate()`, the operand randomly resolves to a concrete value through the `Choices` weighted random selection system.

## Operand Class Hierarchy

### Base Operand Types

```
Operand (abstract base)
  ├── ConstantOperand              → fixed value (from instruction structure)
  ├── ImmediateOperand             → integer immediate
  │     ├── SignedImmediateOperand
  │     └── ImmediatePartialOperand
  ├── ChoicesOperand               → weighted random choice
  │     └── RegisterOperand        → select a register from choices
  │           ├── FpRegisterOperand
  │           ├── VectorRegisterOperand
  │           ├── MultiRegisterOperand
  │           └── ImpliedRegisterOperand (fixed by convention, e.g., x0)
  ├── GroupOperand                 → composite (multiple sub-operands)
  │     └── AddressingOperand       → address calculation
  │           ├── BranchOperand     → branch target
  │           │     ├── PcRelativeBranchOperand
  │           │     └── RegisterBranchOperand
  │           ├── LoadStoreOperand   → memory address
  │           │     ├── BaseOffsetLoadStoreOperand
  │           │     ├── BaseIndexLoadStoreOperand
  │           │     └── PcOffsetLoadStoreOperand
  │           └── AluImmediateOperand
```

### RISC-V Specific Operands

```
riscv/inc/OperandRISCV.h:
  ├── VsetvlAvlImmediateOperand     → VSETVL immediate AVL field
  ├── VsetvlVtypeImmediateOperand   → VSETVL immediate VTYPE field
  ├── VectorMaskOperand             → vector mask bit
  ├── BaseOffsetBranchOperand       → RISC-V branch format
  ├── ConditionalBranchOperandRISCV → BEQ/BNE style conditional branch
  ├── CompressedConditionalBranchOperandRISCV → C.BEQZ/C.BNEZ
  ├── CompressedRegisterOperandRISCV → C extension register (3-bit encoding)
  ├── VectorBaseOffsetLoadStoreOperandRISCV → vector unit-stride LDST
  ├── VectorStridedLoadStoreOperandRISCV → vector strided LDST
  ├── VectorIndexedLoadStoreOperandRISCV → vector indexed LDST
  ├── MultiVectorRegisterOperandRISCV → vector register groups

riscv/inc/RetOperandRISCV.h:
  └── RetOperand → JALR x0, ra, 0 (return instructions)
```

## Address Solving

`AddressingOperand` is the most complex operand type. During `Generate()`, it uses the `AddressSolver` to find valid physical/virtual addresses that satisfy all constraints:

1. Must be within the specified address range
2. Must map to usable memory (not reserved, not page table memory)
3. For load/store: must have proper memory attributes (cacheable, etc.)
4. For branches: target must be executable
5. For paged mode: virtual address must map to a valid physical page

## How to Use It

From Python, operands are controlled implicitly through genInstruction parameters:

```python
# Constrain specific registers
self.genInstruction("ADD##RISCV", {"rd": "x5", "rs1": "x10", "rs2": "x15"})

# Constrain register types
self.genInstruction("LD##RISCV", {"LSTarget": {"base": "x2", "offset": 16}})

# Writing to random GPRs
gprs = self.getRandomGPRs(3, exclude="x0,x2")
self.genInstruction("ADD##RISCV", {"rd": gprs[0], "rs1": gprs[1], "rs2": gprs[2]})
```

## Related Notes

- [[11-instruction-lifecycle]]
- [[13-choices-system]]
- [[14-constraint-system]]
- [[20-address-solving]]
- [[../03-riscv-layer/04-OperandRISCV]]
