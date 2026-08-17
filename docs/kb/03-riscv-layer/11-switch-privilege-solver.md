# SwitchPrivilegeSolverRISCV

**Key files:** `riscv/inc/SwitchPrivilegeSolverRISCV.h`, `riscv/src/SwitchPrivilegeSolverRISCV.cc`
**Key class:** `SwitchPrivilegeSolverRISCV`

## What It Is

`SwitchPrivilegeSolverRISCV` manages transitions between RISC-V privilege levels (U, S, M) during instruction generation. It generates the necessary instruction sequences to safely change privilege mode while preserving processor state.

## How It Works Internally

### Privilege Level Model

RISC-V has three privilege levels (in decreasing order of privilege):
- **M-mode** (Machine, level 3) — highest privilege, always available
- **S-mode** (Supervisor, level 1) — OS kernel level, needs S-mode implemented
- **U-mode** (User, level 0) — application level, needs both S and U implemented

### Transition Mechanisms

**Escalating privilege (U→S, U→M, S→M):**
- Uses ECALL (environment call) to trap into higher privilege mode
- Higher mode's trap handler does the actual mode switch
- The handler preserves previous state (mepc/sepc, mstatus.MPP/SPP)

**De-escalating privilege (M→S, M→U, S→U):**
- Uses MRET (machine return) or SRET (supervisor return)
- Sets mstatus.MPP/SPP and mepc/sepc to target mode + return address
- Executes MRET/SRET to atomically switch mode

### Solver Logic

```cpp
void SwitchPrivilegeSolverRISCV::Solve(
    EPrivilegeLevel current_level,
    EPrivilegeLevel target_level
) {
    if (current_level == target_level) return;

    if (target_level > current_level) {
        // Escalate: generate ECALL sequence
        GenerateEcallRoute(current_level, target_level);
    } else {
        // De-escalate: generate MRET/SRET sequence
        GenerateReturnRoute(current_level, target_level);
    }
}
```

### Integration with Exception Handlers

When switching privilege:
1. The solver ensures exception handler code exists at the target level
2. For ECALL-based switches, the trap handler at the higher level must be set up
3. The solver coordinates with `ExceptionHandlerManager` to ensure handlers are in place

### State Preservation

During privilege switches:
- All caller-saved registers are preserved/restored
- The PC is correctly set for return
- VM context is maintained (page tables don't change across privilege levels)
- Interrupt enables (MIE, SIE, UIE) are managed

## How to Use It

From Python:
```python
# Set privilege level for the current thread
self.setPEstate("PrivilegeLevel", PrivilegeLevelRISCV.M)
# Generate instructions at Machine level
self.genInstruction("MRET##RISCV")
```

## Related Notes

- [[09-initial-setup]]
- [[10-exception-generation]]
- [[../05-exception-handlers/01-overview]]
