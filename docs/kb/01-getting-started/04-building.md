# Building FORCE-RISCV

**Key files:** `Makefile`, `riscv/Makefile`, `CMakeLists.txt`

## Build System

The primary build system is GNU Make. CMake is available as an alternative.

The C++ code is compiled with C++11 (`-std=c++11`). The build links all sources from `base/src/`, `riscv/src/`, and `3rd_party/src/` into a single binary `bin/friscv`.

## Make Targets

```bash
make          # Build bin/friscv (riscv + fpix)
make riscv    # Build bin/friscv only
make fpix     # Build FPIX post-generation engine
make tests    # Build test support + run regression seeds
make enums    # Regenerate enum files from XML definitions
make clean    # Remove all build artifacts
```

### How `make riscv` Works

From `riscv/Makefile`:
1. `make_dir` — creates `bin/`, `make_area/obj/`, `make_area/dep/`
2. Compiles all `.cc` from `riscv/src/`, `base/src/`, and `3rd_party/src/`
3. Links object files into `../bin/friscv` with Python library linkage

Source file discovery is automatic:
```makefile
ARCH_SRCS := $(notdir $(wildcard src/*.cc))
BASE_SRCS := $(notdir $(wildcard ../base/src/*.cc))
THIRD_PARTY_SRCS := $(notdir $(wildcard ../3rd_party/src/*.cc))
ALL_SRCS := $(ARCH_SRCS) $(THIRD_PARTY_SRCS) $(BASE_SRCS) $(SIM_SRCS) $(EXC_LIB_SRCS)
```

### How `make tests` Works

Runs `riscv/Makefile`'s `tests` target, which builds the test builder infrastructure in `utils/builder/test_builder/riscv/`. Also builds seed generation in `utils/regression/seedgen/`.

### How `make fpix` Works

Builds the FPIX post-generation execution engine as a separate binary via `fpix/Makefile`.

## Dependencies

- **g++ >= 5.1** (for C++11 support)
- **Python >= 3.6.1** (with dev headers and libraries)
- **pybind11** — bundled in `3rd_party/inc/pybind11/` (v2.2)
- **pugixml** — bundled in `3rd_party/inc/pugixml/`
- **elfio** — bundled in `3rd_party/inc/elfio/` (for ELF output)
- **optionparser** — bundled in `3rd_party/inc/optionparser/` (CLI parsing)

## Build Output

| Output | Location | Description |
|--------|----------|-------------|
| `friscv` | `bin/` | Main generator binary |
| `fpix_riscv` | `fpix/bin/` | FPIX execution engine (if built) |
| `handcar_cosim.so` | `utils/handcar/` | Prebuilt Handcar shared object |

## Build Configuration

Optimization level: `-O2`
Visibility: `-fvisibility=hidden` (internal symbols hidden)

The include paths for compilation:
```
-I./riscv/inc -I../base/inc -I../3rd_party/inc -I$(PYTHON_INC)
```

## Related Notes

- [[02-quick-start]]
- [[06-running-tests]]
- [[../06-handcar-cosim/05-building-handcar]]
