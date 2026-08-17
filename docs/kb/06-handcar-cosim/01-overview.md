# Handcar Cosim — Overview

**Key files:** `utils/handcar/handcar_cosim.so`, `handcar/regenerate_and_build.bash`

## What It Is

Handcar is a shared library wrapping the **Spike RISC-V ISS** (Instruction Set Simulator). It provides a C API for instruction-level co-simulation during generation. After each instruction is generated, the engine steps the ISS to verify correctness and detect exceptions.

## How It Works

```
FORCE-RISCV C++ Engine
  → GenInstructionAgent::StepInstruction()
    → SimApiHANDCAR (SimAPI implementation)
      → handcar_cosim.so C API
        → Spike ISS
          → Step one instruction
        → Read back register/memory state
      → Compare ISS results with generator state
    → If exception detected: trigger handler generation
```

## Components

| Component | File | Purpose |
|-----------|------|---------|
| `handcar_cosim.so` | `utils/handcar/` | Prebuilt shared library |
| C API header | `utils/handcar/handcar_cosim_wrapper.h` | API declarations |
| SimApiHANDCAR | `utils/handcar/SimApiHANDCAR.h/.cc` | C++ SimAPI wrapper |
| SimLoader | `utils/handcar/SimLoader.h/.cc` | ELF loading and state sync |
| Build script | `handcar/regenerate_and_build.bash` | Rebuild from Spike sources |

## Building from Source

```bash
cd handcar
./regenerate_and_build.bash
```

This script:
1. Clones/updates Spike ISS sources
2. Compiles Spike with FORCE-RISCV wrapper code
3. Produces `utils/handcar/handcar_cosim.so`

A prebuilt `.so` is included for convenience.

## Related Notes

- [[02-c-api]]
- [[../02-core-cpp-engine/06-gen-instruction-agent]]
- [[../07-fpix/01-overview]]
