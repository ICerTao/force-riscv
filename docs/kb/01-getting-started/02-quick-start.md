# Quick Start Guide

**Key files:** `README.md`, `setenv.bash`, `setup`, `Makefile`

## Setup

### Prerequisites

- g++ 5.1 or higher
- Python 3.6.1 or higher

### Clone and Build

```bash
git clone <repo-url>/force-riscv.git
cd force-riscv/
```

### Environment Setup

Either source the environment script (bash):
```bash
source ./setenv.bash
```

Or run the setup script which checks prerequisites and builds:
```bash
./setup
```

The setup script:
1. Checks g++ and Python versions
2. Sources `setenv.bash` to set `PYTHONPATH`
3. Runs `make -j` (builds `bin/friscv`)
4. Runs `make -j tests` (builds test support)
5. Runs `master_run.py` (regression suite)
6. Runs `unit_tests.py` (C++ unit tests)

### Environment Variables

| Variable | Purpose | Default |
|----------|---------|---------|
| `FORCE_CC` | C++ compiler | `g++` |
| `FORCE_PYTHON_VER` | Python version | auto-detected |
| `FORCE_PYTHON_INC` | Python include path | `/usr/include/python3.x` |
| `FORCE_PYTHON_LIB` | Python library path | `/usr/lib/x86_64-linux-gnu/` |

### Manual Build Steps

```bash
source ./setenv.bash
make -j          # builds bin/friscv
make -j tests    # builds test support
```

## Smoke Test

After a successful build:

```bash
bin/friscv -t utils/smoke/test_force.py
```

This generates test_force.Default.ELF and test_force.Default.S in the current directory. The smoke test generates just two instructions: `ADD` followed by `SRA`.

## What You Get

Output files from the smoke test:

| File | Description |
|------|-------------|
| `test_force.Default.ELF` | Binary ELF file for RTL simulators |
| `test_force.Default.S` | Disassembled instructions (human-readable) |
| `gen.log` | Detailed generation log |

## Next Steps

- Read [[05-hello-world-template]] to understand the template structure
- Read [[06-running-tests]] for regression and advanced usage
- Read [[04-building]] for detailed build options
