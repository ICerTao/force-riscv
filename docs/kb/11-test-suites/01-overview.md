# Test Suites — Overview

**Key directories:** `tests/`, `unit_tests/`, `examples/`

## Test Organization

### Integration Tests (`tests/riscv/`)
Organized by feature area:

| Directory | Tests |
|-----------|-------|
| `APIs/` | API functionality tests (28+): genVA, genPA, constraints, state, registers, bitstreams |
| `loop/` | Loop control: beginLoop/endLoop, linear blocks |
| `paging/` | Page tables and VM (18+): page mapping, page faults, memory attributes, Sv39/Sv48 |
| `exception_handlers/` | Exception handler tests (8): fast vs comprehensive, various exception types |
| `branch/` | Branch instruction generation and BNT |
| `vector/` | Vector extension tests (23+): integer, float, permute, mask, indexed loads |
| `state_transition/` | State pre/post condition tests (16+) |
| `privilege_switch/` | U/S/M mode switching |
| `multiprocessing/` | Multi-core/multi-thread tests (6) |
| `thread_group/` | Thread group partitioning |
| `instructions/` | Per-extension instruction tests: g, c, v, priv, zfh |
| `address_solving/` | Address resolution tests |

### Unit Tests (`unit_tests/tests/`)
C++ unit tests organized as:

```
unit_tests/tests/
    base/         # ISA-agnostic framework tests
        Constraint/
        Choices/
        Data/
        GenAgent/
        Memory/
        ...
    riscv/        # RISC-V-specific tests
    fpix/         # FPIX engine tests
```

Each test has: `Makefile`, `Makefile.target`, `*_test.cc`

### Example Templates (`examples/`)
- `riscv/` — User manual examples (24): instruction trees, page crossing, register dependencies, choice modifiers, etc.
- `tutorial/` — Tutorial examples (5): paging exceptions, state transitions, vector math, thread groups

### Smoke Tests (`utils/smoke/`)
Minimal tests for quick build verification: `test_force.py` (2 instructions), `riscv_force.py` (5+ instructions).

## Running Tests

```bash
# Integration tests via regression
master_run.py -f tests/riscv/_def_fctrl.py -c config/_riscv_rv64_fcfg.py

# Single test
master_run.py -f tests/riscv/APIs/_def_fctrl.py -c config/_riscv_rv64_fcfg.py

# C++ unit tests
./utils/regression/unit_tests.py --process-max 8

# Smoke test
bin/friscv -t utils/smoke/test_force.py
```

## Related Notes

- [[../09-test-infrastructure/01-overview]]
- [[../01-getting-started/06-running-tests]]
