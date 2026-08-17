# Project Layout

**Key directories:** All top-level directories in the repository

## Directory Guide

| Directory | Purpose |
|-----------|---------|
| `base/` | ISA-agnostic C++ generation framework. `inc/` has headers, `src/` has implementations. Contains Scheduler, Generator, GenAgent, Instruction, Operand, Register, Choices, Constraint, Memory, VM, State, and output pipeline classes. |
| `riscv/` | RISC-V-specific C++ layer. `inc/` and `src/` extend base classes with RISC-V ISA specifics (instructions, registers, paging, CSRs, vectors). `main.cc` is the entry point. `arch_data/` contains XML definitions for instructions, registers, paging, and choices. |
| `py/` | Python API layer: `base/` (framework classes: Sequence, GenThread, Env), `riscv/` (RISC-V specifics: EnvRISCV, GenThreadRISCV, memory configs), `DV/riscv/trees/` (instruction trees and groupings). |
| `config/` | XML configuration files: `riscv_rv64.config`, `riscv_rv32.config`, `riscv_rv64_sv39.config`, `riscv-cva6.config`. Define ISA limits, file paths, and simulator settings. |
| `fpix/` | Post-generation binary execution engine. Separate build with its own plugin architecture. Produces `fpix_sim.log`. |
| `utils/` | Utilities: `regression/` (test regression framework), `handcar/` (Spike-based cosim shared object), `builder/` (auto-generate test templates from XML), `smoke/` (smoke tests), `enum_classes/` (enum generation). |
| `3rd_party/` | Third-party code: pybind11 (C++/Python binding), pugixml (XML parsing), elfio (ELF writing). |
| `handcar/` | Handcar cosim build scripts. Contains `regenerate_and_build.bash` to rebuild `utils/handcar/handcar_cosim.so` from Spike sources. |
| `tests/` | Test control files (`*_fctrl.py`) organized by test category (APIs, loop, paging, exception_handlers, vector, etc.). |
| `unit_tests/` | C++ unit tests organized under `tests/base/`, `tests/riscv/`, `tests/fpix/`. Each test has a `Makefile` and `*_test.cc`. |
| `examples/` | Example test templates: `riscv/` (user manual examples), `tutorial/` (tutorial templates). |
| `target/` | Target-specific scripts and configs for riscvOVPsim and CORE-V-VERIF integration. |
| `doc/` | User manual (docx/pdf). |
| `bin/` | Build output directory. Contains `friscv` (the main executable) after `make`. |
| `output/` | Test output directory. Created by regression runs. Structure: `output/regression/<template>/<iteration>/`. |

## Key Files

| File | Description |
|------|-------------|
| `riscv/src/main.cc` | Main entry point. Calls `initialize_top_level_resources_RISCV()` then `Scheduler::Run()`. |
| `Makefile` | Top-level build: `make riscv` builds `bin/friscv`, `make fpix` builds FPIX, `make tests` builds test support. |
| `CMakeLists.txt` | Alternative CMake build. Uses pybind11 from `3rd_party/`. |
| `setup` | One-step setup/build script with version checks. |
| `setenv.bash` | Sets `PYTHONPATH` to include `py/`, `utils/`, and builder directories. |
| `version_chk.py` | Semantic version comparison utility. |
| `pyproject.toml` | Python formatter config (Black, isort, line-length=99). |

## Related Notes

- [[04-building]]
- [[../02-core-cpp-engine/01-architecture-overview]]
- [[../04-python-api/01-architecture-overview]]
