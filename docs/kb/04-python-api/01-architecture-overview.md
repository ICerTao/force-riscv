# Python API — Architecture Overview

**Key directories:** `py/base/`, `py/riscv/`, `py/DV/riscv/`

## What It Is

The Python API layer provides the user-facing interface for writing test templates. It has three sub-layers:

- **`py/base/`** — ISA-agnostic framework: `Sequence` (test template base), `GenThread` (per-thread execution), `Env` (global environment), `ChoicesModifier` (bias randomization), `StateTransitionHandler` (pre/post conditions), `InstructionMap` (weighted instruction groups)

- **`py/riscv/`** — RISC-V-specific extensions: `EnvRISCV`, `GenThreadRISCV`, memory configuration modules (`memory.py`, `memory32.py`, `memory39.py`), `AddressTable` and `PcConfig`, `StateTransitionHandlerRISCV`

- **`py/DV/riscv/`** — Design verification content: `instruction_tree.py` (instruction groups with weights), `csr_trees.py`, `vector_tree.py`, counter sequences

## How It Works

```
Python template (*_force.py) imports from py/
  → GenThread calls Interface.genInstruction() (pybind11)
    → C++ backend generates instruction
      → Result flows back through pybind11
```

Every Python API call eventually crosses through pybind11 into the C++ `PyInterface` module. The pybind11 modules are registered as native Python modules (not `.py` files), so they are imported like regular Python modules:
```python
from PyInterface import Interface  # C++ module
from EnumsRISCV import EMemBankType  # C++ module
```

## Key Module Exports

| Module | Source | Key Exports |
|--------|--------|-------------|
| `PyInterface` | C++ | `Interface` class with all API methods |
| `Enums` | C++ | Base enum types |
| `EnumsRISCV` | C++ | RISC-V enum types (paging, memory) |
| `Config` | C++ | Config access |
| `Constraint` | C++ | `ConstraintSet` class |
| `RandomUtils` | C++ | Random sampling utilities |
| `State` / `StateElement` | C++ | State management |
| `VirtualMemory` | C++ | VM query APIs |
| `ThreadDispatcher` | C++ | Thread group management |

## Related Notes

- [[02-sequence-class]]
- [[03-gen-thread]]
- [[04-env-class]]
- [[../02-core-cpp-engine/21-pyinterface-and-pybind11]]
