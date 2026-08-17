# Overview — What is FORCE-RISCV

**Key files:** `README.md`, `CLAUDE.md`
**Key concepts:** Instruction Sequence Generator (ISG), design verification, test templates, Handcar cosim, FPIX

## What It Is

FORCE-RISCV is an **Instruction Sequence Generator (ISG)** for RISC-V processor design verification. It generates randomized but architecturally valid sequences of RISC-V instructions, outputting them as ELF binaries and `.S` disassembly files suitable for feeding into RTL simulators or emulators.

It is not a static test generator. It uses **runtime randomization** combined with a **constraint system** to choose instructions, registers, addresses, and data values. The user controls generation through **test templates** written in Python, which invoke the FORCE-RISCV API.

FORCE-RISCV is integrated with **Handcar** (a Spike-based instruction simulator) for co-simulation during generation, and **FPIX** for post-generation binary execution.

## High-Level Architecture

```
Python Test Templates (_force.py)
       |
Python API (py/base/, py/riscv/)         ← user-facing: Sequence, GenThread, Env
       |
pybind11 bridge (3rd_party/)             ← C++ ↔ Python
       |
C++ RISC-V layer (riscv/)                ← ISA-specific: GeneratorRISCV, InstructionRISCV
       |
C++ base layer (base/)                   ← ISA-agnostic: Scheduler, Generator, GenAgent
       |
Handcar cosim (utils/handcar/)           ← Spike ISS for co-simulation
FPIX (fpix/)                             ← Post-generation binary execution
```

## Generation Flow

1. A Python test template (`*_force.py`) calls APIs like `genInstruction("ADD##RISCV")`
2. The call crosses pybind11 into the C++ `PyInterface` → `Scheduler`
3. `Scheduler` routes the request to the per-thread `Generator`
4. `Generator` dispatches to the appropriate `GenAgent` (instruction, sequence, exception, etc.)
5. The agent creates an `Instruction` object, sets up operands with constraints, and **randomly resolves** operand values through the `Choices` weighted random selection system
6. The instruction is committed to memory, optionally simulated through the ISS
7. When generation completes, `MemoryManager::OutputTest()` produces ELF and `.S` files

## Supported ISA Features

- RV32G and RV64G (IMAFDC + Zicsr + Zifencei)
- V extension 1.0 (vector)
- Full privileged ISA: U, S, M modes
- Virtual memory: Sv32, Sv39, Sv48 (4KB, 2MB, 1GB, 512GB pages)
- Fast and comprehensive exception handlers
- Multiprocess/multithread generation

## Related Notes

- [[02-quick-start]]
- [[05-hello-world-template]]
- [[../02-core-cpp-engine/01-architecture-overview]]
- [[../03-riscv-layer/01-GeneratorRISCV]]
