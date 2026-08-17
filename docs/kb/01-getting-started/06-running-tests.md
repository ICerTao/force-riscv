# Running Tests

**Key files:** `utils/regression/master_run.py`, `utils/regression/forrest_run.py`, `utils/regression/config/_riscv_rv64_fcfg.py`
**Key CLI:** `bin/friscv`, `master_run.py`

## Running FORCE-RISCV Directly

### Basic Invocation

```bash
bin/friscv -t <template_file>
```

Key CLI options:

| Option | Description |
|--------|-------------|
| `-t <file>` | Test template file (`*_force.py`) |
| `--cfg <file>` | Configuration file (default: `config/riscv_rv64.config`) |
| `-s <seed>` | Random seed (e.g., `-s 0x1234`) |
| `--max-instr <n>` | Maximum instructions to generate |
| `--num-cores <n>` | Number of cores |
| `--num-threads <n>` | Number of threads per core |
| `--noiss` | Disable ISS co-simulation (faster) |
| `--nosim` | Disable all simulation |
| `-l <file>` | Log file |
| `--options <str>` | Pass key=value options (e.g., `"MMU=1,all_cacheable=1"`) |
| `--dump <type>` | Dump diagnostic info (e.g., `PageMemAttrJSON`) |

### RV32 Generation

```bash
bin/friscv -t <template> --cfg config/riscv_rv32.config
```

## Running via master_run.py

`master_run.py` is the regression orchestrator. It reads **control files** (`*_fctrl.py`) which specify which templates to run with what options.

### Basic Command

```bash
utils/regression/master_run.py -f <control_file> -c <config_file> -k all
```

### Key Options

| Option | Description |
|--------|-------------|
| `-f <file>` | Control file (`*_fctrl.py`) |
| `-c <file>` | Configuration file (`*_fcfg.py`) |
| `-r <n>` | Number of runs |
| `-z <seed>` | Random seed |
| `-k <mode>` | Keep mode: `all`, `summary`, `none` |
| `-j <launcher>` | Job launcher (e.g., `lsf`) |
| `-x <n>` | Max parallel processes (default: 16) |
| `-t <n>` | Timeout in seconds (default: 600) |
| `--max-instr <n>` | Max instructions per test |
| `--no-sim` | Disable simulation |
| `--num-cores <n>` | Number of cores |
| `--num-threads <n>` | Number of threads |

### Examples

```bash
# RV64 regression
utils/regression/master_run.py -f tests/riscv/_def_fctrl.py \
    -c utils/regression/config/_riscv_rv64_fcfg.py -k all

# RV32 regression
utils/regression/master_run.py -f tests/riscv/_rv32_fctrl.py \
    -c utils/regression/config/_riscv_rv32_fcfg.py -k all

# Single test from examples
utils/regression/master_run.py -f examples/riscv/_def_fctrl.py \
    -c utils/regression/config/_riscv_rv64_fcfg.py -k all
```

## Control Files (`*_fctrl.py`)

Control files define what to run. Structure:

```python
control_items = [
    {
        "fname": "basic_random_01_force.py",      # template filename (or glob)
        "options": {                                # master_run options
            "max-instr": 10000,
            "num-threads": 1,
            "timeout": 600,
        },
        "generator": {                              # friscv CLI options
            "--cfg": "config/riscv_rv64.config",
            "--options": '"PrivilegeLevel=1"',
        },
    },
]
```

- `fname` supports globs: `"fname": "*_force.py"` matches all templates in the directory
- `options` overrides master_run defaults (instruction count, timeout, threads)
- `generator` passes options directly to `bin/friscv`

## Configuration Files (`*_fcfg.py`)

Configuration files define the application chain:

```python
master_config = {
    "force":    { ... },    # FORCE-RISCV generator
    "fpix_riscv": { ... },  # FPIX execution engine
    "rtl":      { ... },    # RTL simulator
}

sequence_app_opts = [("force", {}), ("fpix_riscv", {}), ("rtl", {}), ("fruntoctrl", {})]
```

Common configs:

| Config | Purpose |
|--------|---------|
| `_riscv_rv64_fcfg.py` | Standard RV64 regression |
| `_riscv_rv32_fcfg.py` | Standard RV32 regression |
| `_coverage_fcfg.py` | Coverage-focused runs |
| `_mp_fcfg.py` | Multi-processor focused runs |

## Output Directory

Output goes to `output/regression/<template_name>/<iteration>/`:

```
output/regression/basic_random_01_force/00000/
    basic_random_01_force.Default.ELF    # ELF binary
    basic_random_01_force.Default.S      # Disassembly
    gen.log                              # Generation log
    sim.log                              # Simulation log (if sim enabled)
    fpix_sim.log                         # FPIX execution log (if fpix ran)
```

## Unit Tests

```bash
# Run all C++ unit tests
./utils/regression/unit_tests.py

# With parallel workers
./utils/regression/unit_tests.py --process-max 8

# Clean rebuild + run
./utils/regression/unit_tests.py --clean
```

## Related Notes

- [[05-hello-world-template]]
- [[../09-test-infrastructure/02-master-run]]
- [[../09-test-infrastructure/04-control-files]]
- [[../09-test-infrastructure/05-config-files]]
- [[../12-debugging-troubleshooting/01-output-files-guide]]
