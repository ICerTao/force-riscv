# RegisterRISCV

**Key files:** `riscv/inc/RegisterRISCV.h`, `riscv/src/RegisterRISCV.cc`, `riscv/inc/RegisterInitPolicyRISCV.h`, `riscv/inc/RegisterReserverRISCV.h`
**Key classes:** RISC-V register definitions, `RegisterInitPolicyRISCV`, `RegisterReserverRISCV`

## What It Is

RISC-V-specific register definitions and initialization policies. Defines the register file layout for RV32/RV64, including GPRs (x0-x31), FPRs (f0-f31), CSRs (mstatus, satp, stvec, mtvec, etc.), and vector registers (v0-v31).

## Register Categories

### General Purpose Registers (x0-x31)

- x0 = zero (hardwired to 0, writes ignored)
- x1 = ra (return address)
- x2 = sp (stack pointer)
- x3 = gp (global pointer)
- x4 = tp (thread pointer)
- x5-x7 = t0-t2 (temporaries)
- x8 = s0/fp (saved register / frame pointer)
- x9 = s1 (saved register)
- x10-x17 = a0-a7 (arguments)
- x18-x27 = s2-s11 (saved registers)
- x28-x31 = t3-t6 (temporaries)

### Floating-Point Registers (f0-f31)

32 floating-point registers. For RV32D/RV64D, each register holds a 64-bit double-precision value.

### Control and Status Registers (CSRs)

Key CSRs for privileged ISA:

| CSR | Purpose |
|-----|---------|
| `mstatus` | Machine status (MIE, MPIE, MPP, etc.) |
| `mtvec` | Machine trap vector base address |
| `mepc` | Machine exception program counter |
| `mcause` | Machine trap cause |
| `mtval` | Machine trap value |
| `mie` / `mip` | Machine interrupt enable/pending |
| `satp` | Supervisor address translation and protection |
| `stvec` | Supervisor trap vector base address |
| `sepc` | Supervisor exception program counter |
| `scause` | Supervisor trap cause |
| `stval` | Supervisor trap value |

### Vector Registers (v0-v31)

32 vector registers. Each has a configurable element width (SEW: 8/16/32/64 bits) and maximum length (VLEN, up to 512 bits per the config limit). v0 is special — it's used as the mask register when masking is enabled.

### System Registers — Privilege Mode

```
privilege.MODE    → current privilege level (U=0, S=1, M=3)
```

## RegisterInitPolicyRISCV

Controls how registers are initialized at startup:
- x0 → always 0 (ReadOnlyZeroRegister)
- sp → initialized to a valid stack address
- gp → initialized to a global pointer value
- CSRs → initialized to reasonable defaults (mstatus.MPP=M, SIE=0, etc.)

## RegisterReserverRISCV

RISC-V-specific register reservation that respects:
- x0 cannot be reserved (always available as zero source)
- Registers used by the ABI convention can be protected
- Exception handler scratch registers must be reserved

## Related Notes

- [[../02-core-cpp-engine/15-register-system]]
- [[06-EnumsRISCV]]
- [[../05-exception-handlers/01-overview]]
