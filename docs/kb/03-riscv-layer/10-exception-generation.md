# Exception Generation

**Key files:** `riscv/inc/GenExceptionAgentRISCV.h`, `riscv/src/GenExceptionAgentRISCV.cc`
**Key class:** `GenExceptionAgentRISCV : GenExceptionAgent`

## What It Is

`GenExceptionAgentRISCV` handles RISC-V-specific exception injection during instruction generation. It generates instructions that are designed to trigger architectural exceptions (page faults, illegal instructions, ECALL, misaligned accesses, etc.), then generates the exception handler code to recover from them.

## Exception Types

| Exception | Cause | How Triggered |
|-----------|-------|---------------|
| Instruction Page Fault | Execute from non-valid page | Branch to unmapped VA |
| Load Page Fault | Load from non-valid page | Load from unmapped VA |
| Store Page Fault | Store to non-valid page | Store to unmapped VA |
| Instruction Access Fault | Execute from inaccessible PA | Execute from protected region |
| Load Access Fault | Load from inaccessible PA | Load from PMP-protected region |
| Store Access Fault | Store to inaccessible PA | Store to PMP-protected region |
| Illegal Instruction | Invalid opcode | Generate undefined encoding |
| ECALL (U/S/M) | Environment call | Execute ECALL instruction |
| Breakpoint | Debug breakpoint | Execute EBREAK instruction |
| Misaligned Load/Store | Non-aligned access | Load from misaligned VA |

## How Exception Generation Works

### Request Flow

```cpp
GenExceptionAgentRISCV::HandleRequest() {
    // 1. Select exception type (from choice tree or explicit request)
    EExceptionType exc_type = ChooseExceptionType();

    // 2. Determine trigger instruction
    Instruction* trigger = CreateExceptionTrigger(exc_type);

    // 3. Generate trigger instruction
    trigger->Setup(request, generator);
    trigger->Generate(generator);
    generator->CommitInstruction(trigger, request);

    // 4. After simulation detects the exception:
    //    The exception handler generates recovery code
    //    - Save processor state
    //    - Handle the exception
    //    - Restore state and return
}
```

### Integration with the ISS

During co-simulation, when an exception instruction is stepped through the ISS (Handcar), the ISS detects the exception and reports it back. The `GenInstructionAgent` checks `HasExceptionEvent()` after each step and triggers the exception handler flow if an exception occurred.

### Fast vs Full Exception Handling

- **Fast exception handling** — minimal context save, quick recovery, for throughput
- **Comprehensive exception handling** — full state save/restore, supports nesting, for correctness testing

## Related Notes

- [[11-switch-privilege-solver]]
- [[../02-core-cpp-engine/08-gen-exception-agent]]
- [[../05-exception-handlers/01-overview]]
