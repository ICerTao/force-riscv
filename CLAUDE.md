# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

FORCE-RISCV is an instruction sequence generator (ISG) for RISC-V processor design verification. It produces randomized but valid RISC-V instruction sequences, outputting ELF binaries and disassembly (.S) files. Test templates written in Python control generation via FORCE-RISCV APIs.

## Build and test commands

```bash
# Set environment (must be done once per shell)
source ./setenv.bash
# or run in a subshell:
./setenv.bash

# Full build (C++ engine + Handcar cosim)
make -j

# Build and run both integration and unit tests
make -j tests

# Run regression suite
./utils/regression/master_run.py

# Run unit tests
./utils/regression/unit_tests.py

# Quick smoke test after build
bin/friscv -t utils/smoke/test_force.py

# RV32 generation
bin/friscv -t <template> --cfg config/riscv_rv32.config

# Run generation via master_run with control files
utils/regression/master_run.py -f <_fctrl.py> -c utils/regression/config/_riscv_rv64_fcfg.py -k all

# Build Handcar cosim (requires Spike dependencies)
cd handcar && ./regenerate_and_build.bash

# Clean build artifacts
make clean

# Enum regeneration (after modifying ISA enums)
make enums
```

### Environment variables

- `FORCE_CC` — C++ compiler (default: `g++`)
- `FORCE_PYTHON_VER` — Python version (auto-detected)
- `FORCE_PYTHON_INC` — Python include path
- `FORCE_PYTHON_LIB` — Python library path

## Architecture

### Layered structure

```
Python test templates (_force.py)
       |
Python API (py/base/, py/riscv/)       ← user-facing APIs, Sequences, GenThread, Env
       |
pybind11 bindings (3rd_party/)         ← C++/Python bridge
       |
C++ RISC-V layer (riscv/)              ← ISA-specific generation logic
       |
C++ base layer (base/)                 ← ISA-agnostic generation framework
       |
Handcar cosim (utils/handcar/)         ← Spike-based instruction simulator (.so)
FPIX (fpix/)                           ← Post-generation binary execution
```

### C++ core

- **`base/`** — Architecture-independent instruction generation framework: `Generator`, `GenAgent`, `Scheduler`, `State`, `Choices`, `Operand`, page table and virtual memory management, constraint system.
- **`riscv/`** — RISC-V-specific classes that extend base classes: `GeneratorRISCV`, `GenSequenceAgentRISCV`, `InstructionRISCV`, `OperandRISCV`, virtual memory managers for Sv32/Sv39/Sv48, CSR handling, exception generation.
- **`riscv/src/main.cc`** — Entry point. Initializes `TopLevelResourcesRISCV`, runs the `Scheduler`, dumps results.
- **`3rd_party/`** — Contains pybind11 for Python/C++ binding. Header `riscv/inc/py_modules/PyEnumsRISCV.h` defines the Python-visible enum bindings.
- Build links `base/src/*.cc`, `riscv/src/*.cc`, and `3rd_party/src/*.cc` into `bin/friscv`.

### Python API (`py/`)

- **`py/base/`** — Framework classes: `Sequence` (base for test templates), `GenThread`, `Env`, `GenSemaphore`, `StateTransitionHandler`, `ChoicesModifier`, `InstructionMap`.
- **`py/base/exception_handlers/`** — Exception handler assignment and reusable exception sequences.
- **`py/riscv/`** — RISC-V-specific: `EnvRISCV`, `GenThreadRISCV`, `AddressTable`, `MemoryBank` variants (memory.py, memory32.py, memory39.py, memory-cva6.py), `StateTransitionHandlerRISCV`, `SecurityState`.
- **`py/DV/riscv/trees/instruction_tree.py`** — ISA instruction string definitions used in `genInstruction("ADD##RISCV")` calls. `csr_trees.py` and `vector_tree.py` define CSR and vector instruction groupings.

### Test templates

Test templates are Python scripts (naming convention: `*_force.py`) that:
1. Import `EnvRISCV`, `GenThreadRISCV`, `Sequence`
2. Define a `MainSequence` class with a `generate()` method
3. Export `MainSequenceClass`, `GenThreadClass`, `EnvClass` module-level variables

Control files (`*_fctrl.py`) specify which template to run, iteration count, instruction count, and configuration options.

### Configuration

- **`config/`** — XML config files: `riscv_rv64.config`, `riscv_rv32.config`, `riscv_rv64_sv39.config`, `riscv-cva6.config`. Define ISA limits, physical address ranges, vector widths, page sizes, etc.
- **`utils/regression/config/`** — Regression config files (`_*_fcfg.py`) controlling master_run behavior.

### Handcar cosim

`utils/handcar/` contains a prebuilt `handcar_cosim.so` — a shared library wrapping the Spike RISC-V simulator. Used for instruction-level simulation during generation to validate generated code. The C API is in `handcar_cosim_wrapper.h`. Rebuild via `handcar/regenerate_and_build.bash`.

### FPIX

`fpix/` is a separate C++ component that performs post-generation binary execution/simulation. It loads the generated ELF and simulates execution, producing `fpix_sim.log`.

### Output files

Generated per-template into `output/regression/<template_name>/<iteration>/`:
- `*.Default.ELF` — Binary test for RTL simulators
- `*.Default.S` — Human-readable disassembly
- `gen.log` — Generation process details
- `sim.log` / `fpix_sim.log` — Simulated execution trace

## Code formatting

Pre-commit hooks use Black (Python) with line-length=99. Config in `pyproject.toml` and `.pre-commit-config.yaml`.
