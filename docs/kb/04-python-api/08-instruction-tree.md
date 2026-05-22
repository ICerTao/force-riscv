# Instruction Tree

**Key files:** `py/DV/riscv/trees/instruction_tree.py`
**Key concept:** Instruction groupings and weighted random selection

## What It Is

`instruction_tree.py` defines all instruction groupings used by test templates. Each group is a Python dictionary mapping instruction name strings to integer weights, wrapped in an `InstructionMap`. Groups range from narrow subsets (e.g., just RV32I instructions) to comprehensive supersets (e.g., all RV64G instructions).

## Instruction Naming Convention

```
"MNEMONIC#variant#RISCV"
```
- `##RISCV` — standard RISC-V suffix
- `#RV32I#` / `#RV64I#` — ISA variant infix when instructions differ between RV32 and RV64
- Examples: `"ADD##RISCV"`, `"SLLI#RV32I#RISCV"`, `"SLLI#RV64I#RISCV"`, `"C.ADD##RISCV"`

## Key Instruction Groups

### ISA Subset Groups

| Group | Contents |
|-------|----------|
| `RV32I_instructions` | Base RV32I: ADD, ADDI, LW, SW, BEQ, JAL, ... |
| `RV64I_instructions` | RV64I extensions: LD, SD, ADDIW, SLLIW, ... |
| `RV32G_instructions` | RV32G: RV32I+M+A+F+D+Zifencei |
| `RV_G_instructions` | RV64G: RV32I+RV64I+M+A+F+D+Zifencei |
| `RV32M_instructions` | Integer multiply/divide (RV32) |
| `RV64M_instructions` | Integer multiply/divide (RV64) |
| `RV32A_instructions` | Atomics (RV32) |
| `RV64A_instructions` | Atomics (RV64) |
| `Zicsr_instructions` | CSR instructions |
| `Zifencei_instructions` | FENCE.I |

### Functional Unit Groups

| Group | Contents |
|-------|----------|
| `BranchJump_instructions` | BEQ, BNE, BLT, BGE, BLTU, BGEU, JAL, JALR |
| `ALU_Int32_instructions` | 32-bit ALU: ADDW, SUBW, SLLW, SRLW, SRAW, ... |
| `ALU_Int64_instructions` | 64-bit ALU: ADD, SUB, SLL, SRL, SRA, XOR, OR, AND, ... |
| `ALU_Int_All_instructions` | All integer ALU (32+64+M+C) |
| `ALU_Float_All_instructions` | All floating-point ALU |
| `LDST_All_instructions` | All load/store (integer + float + compressed) |
| `RV_C_instructions` | All compressed extension instructions |

### Sub-Groups

```python
LD_Int_instructions      # integer loads
ST_Int_instructions      # integer stores
LD_Float_instructions    # float loads
ST_Float_instructions    # float stores
LDST_Byte_instructions   # byte loads/stores
LDST_Half_instructions   # halfword
LDST_Word_instructions   # word
LDST_Double_instructions # doubleword
```

## How to Use

```python
from DV.riscv.trees.instruction_tree import *

class MainSequence(Sequence):
    def generate(self, **kargs):
        # Use a predefined group
        instr = self.pickWeighted(RV_G_instructions)
        self.genInstruction(instr)

        # Use a custom group
        custom = {"ADD##RISCV": 10, "SUB##RISCV": 5, "SLL##RISCV": 3}
        instr = self.pickWeighted(custom)
        self.genInstruction(instr)
```

## Related Notes

- [[07-instruction-map]]
- [[16-csr-trees-and-vector-tree]]
- [[02-sequence-class]]
