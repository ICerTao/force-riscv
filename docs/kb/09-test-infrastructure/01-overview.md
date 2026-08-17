# Test Infrastructure — Overview

**Key files:** `utils/regression/master_run.py`, `utils/regression/forrest_run.py`
**Key concept:** Master-worker regression orchestration

## What It Is

The test infrastructure is a master-worker regression system. `master_run.py` is the orchestrator — it parses control files, spawns worker processes, and collects results. `forrest_run.py` is each worker — it runs a single generation task.

## Architecture

```
master_run.py
  → Parse CLI args (-f control_file, -c config_file)
  → Load control items from *_fctrl.py
  → Expand globs, create _frun.py for each test
  → ProcessQueue spawns workers
    → Each worker runs: forrest_run.py -f <_frun.py>
      → ExecuteController runs app chain:
        → bin/friscv (generation)
        → fpix/bin/fpix_riscv (post-simulation)
        → RTL simulator (if configured)
  → Collect results, write summary
```

## Key Files

| File | Purpose |
|------|---------|
| `master_run.py` | Main orchestrator: CLI parsing, worker spawning, results |
| `forrest_run.py` | Per-task worker: reads _frun.py, runs execution |
| `master_init.py` | CLI parameter definitions and defaults |
| `regression_utils.py` | Path verification, environment checks |

## Control and Config Files

### Control Files (`*_fctrl.py`)
Define which templates to run:
```python
control_items = [
    {"fname": "*.py", "options": {"max-instr": 10000},
     "generator": {"--cfg": "config/riscv_rv64.config"}}
]
```

### Config Files (`*_fcfg.py`)
Define the application chain:
```python
master_config = {"force": {...}, "fpix_riscv": {...}, "rtl": {...}}
sequence_app_opts = [("force", {}), ("fpix_riscv", {}), ("rtl", {}), ("fruntoctrl", {})]
```

## Common Commands

```bash
# Standard regression
master_run.py -f tests/riscv/_def_fctrl.py -c config/_riscv_rv64_fcfg.py -k all

# RV32 regression
master_run.py -f tests/riscv/_rv32_fctrl.py -c config/_riscv_rv32_fcfg.py -k all

# Single run with fixed seed
master_run.py -f examples/riscv/_def_fctrl.py -c config/_riscv_rv64_fcfg.py -z 0x1
```

## Output Structure

```
output/regression/<template>/<iteration>/
    *.Default.ELF        # ELF binary
    *.Default.S          # Disassembly
    gen.log              # Generation log
    sim.log              # Simulation log
    fpix_sim.log         # FPIX execution log
```

## Related Notes

- [[../01-getting-started/06-running-tests]]
- [[04-control-files]]
- [[05-config-files]]
