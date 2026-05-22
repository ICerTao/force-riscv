# InstructionRISCV

**Key files:** `riscv/inc/InstructionRISCV.h`, `riscv/src/InstructionRISCV.cc`
**Key classes:** `RetInstruction`, `VectorAMOInstructionRISCV`, `VsetvlInstruction`

## What It Is

RISC-V-specific instruction subclasses that extend the base `Instruction` types with ISA-specific encoding and behavior. The main instruction types (BranchInstruction, LoadStoreInstruction, etc.) are generic enough to be in `base/`, but a few instruction types need RISC-V-specific handling.

## RISC-V Instruction Classes

### RetInstruction

Models the RISC-V return pseudo-instruction: `JALR x0, ra, 0` (or similar variants). The base `RetInstruction` handles the generic return pattern; RISC-V-specific operands handle the JALR encoding.

### VectorAMOInstructionRISCV

Extends `LoadStoreInstruction` for RISC-V vector atomic memory operations. Handles:
- Vector AMO encoding (vamoswape, vamoadd, etc.)
- Vector register operand resolution
- Element width and SEW configuration

### VsetvlInstruction

Models the RISC-V `VSETVLI`/`VSETVL` instruction that configures vector unit state:
- **AVL** (Application Vector Length) — immediate or register value
- **VTYPE** — vector type encoding: SEW (selected element width), LMUL (length multiplier), VTA (tail agnostic), VMA (mask agnostic)

Key operands:
- `VsetvlAvlOperand` — AVL field (immediate or x0/xN register)
- `VsetvlVtypeOperand` — VTYPE field (immediate or register)

### Compressed Instruction Handling

RISC-V compressed (C extension) instructions are handled primarily through the operand system (`CompressedRegisterOperandRISCV` maps 5-bit GPR indices to 3-bit compressed encoding), not through special instruction subclasses.

## How It Works Internally

Each RISC-V instruction follows the standard lifecycle (see [[../02-core-cpp-engine/11-instruction-lifecycle]]), but with RISC-V-specific behavior in:

- **Setup**: Applies RISC-V-specific operand constraints (e.g., x0 is always zero, no writes to x0)
- **Generate**: Uses RISC-V-specific choice trees for register selection (e.g., compressed register subset x8-x15)
- **Commit**: Encodes RISC-V opcode fields (opcode, funct3, funct7, etc.)

## How to Use It

Not directly user-facing. Instructions are selected by name from Python:
```python
self.genInstruction("ADD##RISCV")         # Standard RISC-V
self.genInstruction("VADD##RISCV")        # Vector
self.genInstruction("C.ADD##RISCV")       # Compressed
```

## Related Notes

- [[04-OperandRISCV]]
- [[../02-core-cpp-engine/11-instruction-lifecycle]]
- [[12-vector-extension]]
