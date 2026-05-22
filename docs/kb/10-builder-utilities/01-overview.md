# Builder Utilities — Overview

**Key files:** `utils/builder/instruction_builder/riscv/`, `utils/builder/register_builder/riscv/`, `utils/builder/test_builder/riscv/`

## What It Is

The builder utilities auto-generate C++ code, test templates, and control files from XML instruction definitions. There are three builders:

### Instruction Builder
`utils/builder/instruction_builder/riscv/`

Reads input XML from `input/g_instructions_starter.xml` etc., processes instruction definitions through format adjusters (G, C, V, privileged extensions), and outputs complete XML instruction files to `output/g_instructions.xml` etc. These output files go into `riscv/arch_data/instr/` for use by the engine.

### Register Builder
`utils/builder/register_builder/riscv/`

Generates register definition XML files from register specifications. Handles CSR tree generation, application register definitions, boot priority configuration, and vector register setup.

### Test Builder
`utils/builder/test_builder/riscv/`

Auto-generates complete test suites:
1. **read_inputs()** — parses XML instruction files
2. **write_tests()** — groups instructions, generates `*_force.py` templates for each group
3. **write_ctrl_files()** — generates `_def_fctrl.py`, `_noiss_fctrl.py`, `_perf_fctrl.py` control files

### Shared Infrastructure
`utils/builder/shared/` provides base classes:
- `InstructionFileParser` — XML parsing for instruction definitions
- `CtrlFileBuilder` — control file template generation
- `BaseTestBuilder` — test template generation framework
- `Instruction` / `Register` — instruction and register model classes

## When to Use

- **After modifying the ISA** — run instruction_builder and register_builder to regenerate C++ definitions
- **After adding new instructions** — run test_builder to auto-generate test templates for the new instructions
- **During development** — `make tests` automatically runs the test builder

## Related Notes

- [[../03-riscv-layer/14-arch-data-xml]]
- [[../13-extending-force/01-overview]]
