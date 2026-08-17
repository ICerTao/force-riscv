# Hello World — Understanding a Test Template

**Key files:** `examples/riscv/basic_random_01_force.py`, `utils/smoke/test_force.py`
**Key classes:** `Sequence`, `InstructionMap`
**Key convention:** `genInstruction("MNEMONIC##RISCV")`

## Template Structure

Every FORCE-RISCV template is a Python file (convention: `*_force.py`) that must export three module-level variables:

```python
MainSequenceClass = MainSequence   # The sequence class to run
GenThreadClass = GenThreadRISCV   # The per-thread execution context
EnvClass = EnvRISCV               # The global environment
```

These are discovered by the C++ engine at runtime via `PyInterface::GenerateTemplate()`.

## Minimal Template

From `utils/smoke/test_force.py` — the simplest possible template:

```python
from riscv.EnvRISCV import EnvRISCV
from riscv.GenThreadRISCV import GenThreadRISCV
from base.Sequence import Sequence

class MainSequence(Sequence):
    def generate(self, **kargs):
        self.genInstruction("ADD##RISCV")
        self.genInstruction("SRA##RISCV")

MainSequenceClass = MainSequence
GenThreadClass = GenThreadRISCV
EnvClass = EnvRISCV
```

This generates exactly two instructions: `ADD` followed by `SRA`. All operands (registers, immediate values) are **randomized automatically** by the engine.

## How `genInstruction()` Works

`genInstruction()` is the core API. The instruction name follows the convention `"MNEMONIC##RISCV"`:

- `##RISCV` is the standard RISC-V suffix
- Variants use an infix: `"SLLI#RV32I#RISCV"` vs `"SLLI#RV64I#RISCV"`
- All valid instruction strings are defined in `py/DV/riscv/trees/instruction_tree.py`

The method optionally accepts keyword arguments to constrain operands:
```python
self.genInstruction("ADD##RISCV", {"rd": "x5", "rs1": "x3", "rs2": "x7"})
```

## Instruction Groups and Weighted Selection

The real power comes from using `pickWeighted()` with instruction groups:

```python
from DV.riscv.trees.instruction_tree import *

class MainSequence(Sequence):
    def generate(self, **kargs):
        instruction_group = RV_G_instructions       # All RV64G instructions
        for _ in range(100):
            instr = self.pickWeighted(instruction_group)
            self.genInstruction(instr)
```

Predefined groups from `instruction_tree.py`:

| Group | Contents |
|-------|----------|
| `RV32I_instructions` | Base RV32I (ADD, ADDI, LW, SW, BEQ, JAL, ...) |
| `RV64I_instructions` | RV64I extensions (LD, SD, ADDIW, SLLIW, ...) |
| `RV_G_instructions` | Full RV64G (I+M+A+F+D+C+Zifencei) |
| `RV32_G_instructions` | Full RV32G |
| `BranchJump_instructions` | All branches and jumps |
| `LDST_All_instructions` | All load/store variants |
| `ALU_Int_All_instructions` | All integer ALU (32+64+M+C) |
| `ALU_Float_All_instructions` | All floating-point ALU |

## Three Required Classes in Detail

### MainSequence

The entry point for instruction generation. Must have a `generate()` method. Inherits from `Sequence` which provides:

- `genInstruction(name, **kargs)` — generate one instruction
- `pickWeighted(choices)` — weighted random selection from a dict/InstructionMap
- `getOption(name)` — read generator options (from control file or CLI)
- `getGlobalState(name)` — read ISA-wide state (e.g., `"AppRegisterWidth"`)
- `genPA()` / `genVA()` — generate physical/virtual addresses
- `reserveRegister()` / `readRegister()` / `writeRegister()` — register management

### GenThreadRISCV (GenThreadClass)

The per-thread execution context. During setup it:
1. Allocates boot region memory
2. Runs the `InitialSetup` sequence
3. Creates and installs the address table
4. Installs exception handlers and state transition handlers

### EnvRISCV (EnvClass)

The global environment. During generation it:
1. Sets up the reset region (ResetPC at `0x50000000`)
2. Allocates exception handler memory
3. Configures thread groups for multi-threaded generation
4. Creates and manages all `GenThread` instances

## Running the Template

```bash
# Direct invocation
bin/friscv -t examples/riscv/basic_random_01_force.py

# With control file and master_run
utils/regression/master_run.py -f examples/riscv/_def_fctrl.py \
    -c utils/regression/config/_riscv_rv64_fcfg.py -k all
```

## Related Notes

- [[06-running-tests]]
- [[../04-python-api/02-sequence-class]]
- [[../04-python-api/08-instruction-tree]]
- [[../04-python-api/03-gen-thread]]
- [[../04-python-api/04-env-class]]
