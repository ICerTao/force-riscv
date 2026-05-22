# Exception Handler Framework — Overview

**Key files:** `py/base/exception_handlers/`, `py/riscv/exception_handlers/`

## What It Is

The exception handler framework generates instruction sequences that handle exceptions and interrupts detected during ISS co-simulation. When the ISS reports an exception (page fault, illegal instruction, ECALL, interrupt, etc.), the framework generates appropriate handler code — saving state, handling the exception, restoring state, and returning.

## Two Modes

### Fast Exception Handling
- **2 scratch registers** — minimal context save
- **Simple dispatch** — direct jump to handler
- **No nesting** — handled exceptions can't be interrupted
- **High throughput** — minimal overhead per exception
- Used in `default_fast_exception_handlers.json`

### Comprehensive Exception Handling
- **18 scratch registers** — full context save/restore
- **Full dispatch** — state save, handler invocation, state restore
- **Supports nesting** — exceptions can be taken within handlers
- **Role-based register allocation** — PRIV_LEVEL_VALUE, CAUSE_VALUE, EC_VALUE, ARGUMENT, TEMPORARY, CALLER_SAVED, CALLEE_SAVED
- Used in `default_comprehensive_exception_handlers.json`

## Architecture

```
ExceptionHandlerManager
  → ThreadHandlerSet (one per privilege level)
    → PrivilegeLevelHandlerSet (one per exception code)
      → HandlerSubRoutines (save, dispatch, restore)
```

Each handler set generates:
1. **Vector table** — 0x80-byte JAL branches at mtvec/stvec base
2. **Save routine** — save processor state depending on mode
3. **Dispatch** — identify exception cause, call specific handler
4. **Restore routine** — restore state and MRET/SRET

## RISC-V Specifics

- **mtvec** / **stvec** — trap vector base addresses
- **0x80-byte vectors** — 32 bytes per exception × 4 (JAL instruction width for RV64)
- **Privilege levels** — U, S, M each have their own handler sets
- **Trap delegation** — `medeleg`/`mideleg` route exceptions to S-mode

## Key Files

| File | Purpose |
|------|---------|
| `ExceptionHandlerManagerRISCV.py` | Top-level manager for RISC-V |
| `ThreadHandlerSetRISCV.py` | Per-thread handler set creation |
| `PrivilegeLevelHandlerSetRISCV.py` | Per-privilege-level handler set |
| `FastExceptionHandlers.py` | Fast-mode handler sequences |
| `ComprehensiveRecoveryAddressHandler.py` | Comprehensive-mode handler sequences |
| `default_fast_exception_handlers.json` | Fast handler configuration |
| `default_comprehensive_exception_handlers.json` | Comprehensive handler configuration |

## Related Notes

- [[../04-python-api/05-GenThreadRISCV]]
- [[../03-riscv-layer/10-exception-generation]]
- [[../03-riscv-layer/11-switch-privilege-solver]]
