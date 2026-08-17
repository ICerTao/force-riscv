# GeneratorRISCV

**Key files:** `riscv/inc/GeneratorRISCV.h`, `riscv/src/GeneratorRISCV.cc`
**Key classes:** `GeneratorRISCV : Generator`

## What It Is

`GeneratorRISCV` extends the base `Generator` with RISC-V-specific behavior. It implements the pure virtual methods required by `Generator`, providing RISC-V register naming, instruction spacing rules, branch-not-taken space reservations, privilege mode awareness, and PC advancement.

## How It Works Internally

### Constructor

```cpp
GeneratorRISCV() : Generator(-1ull)  // full 64-bit PC alignment mask
```

The `-1ull` mask means no alignment restriction on PC (64-bit address space).

### Setup

```cpp
void GeneratorRISCV::Setup(uint32 threadId) {
    Generator::Setup(threadId);        // Initialize base subsystems
    // Look up the privilege mode register field
    mpPrivilegeField = mRegisterFile->RegisterFieldLookup("privilege.MODE");
}
```

### Key Virtual Method Implementations

| Method | RV64 Value | Purpose |
|--------|-----------|---------|
| `InstructionSpace()` | 36 | Minimum bytes between instruction streams (for BNT patching) |
| `BntReserveSpace()` | 36 | Space reserved within instruction stream for BNT patches |
| `BntMinSpace()` | 4 | Minimum bytes for a compressed instruction (C extension) |
| `GetGPRName(n)` | `"x" + to_string(n)` | GPR naming convention (x0-x31) |
| `GetGPRExcludes()` | `"0"` | x0 is always zero, never selected |

### PC Advancement

```cpp
void GeneratorRISCV::AdvancePC() {
    mpPC->Advance(4);  // Standard RISC-V instruction is 4 bytes
}
```

### Privilege Mode Awareness

```cpp
void GeneratorRISCV::RegisterUpdateSystem(Register* reg) {
    // Check if the written register is in the current VM regime context
    // If so, trigger VM update to handle SATP/MODE changes
    if (mpPrivilegeField && IsVmRegimeRegister(reg)) {
        mpVmManager->UpdateVmRegime();
    }
}
```

### Operand Type Compatibility

```cpp
bool GeneratorRISCV::OperandTypeCompatible(EOperandType t1, EOperandType t2) {
    return (t1 == GPR && t2 == GPR) || (t1 == VECREG && t2 == VECREG);
}
```

## How to Use It

Not directly user-facing. Instances are created by the `Scheduler` via `ArchInfoRISCV::CreateGenerator()`. Users interact with it through the Python API's `GenThreadRISCV`, which forwards calls to the C++ generator.

## Related Notes

- [[../02-core-cpp-engine/04-generator]]
- [[02-ArchInfoRISCV]]
- [[../02-core-cpp-engine/23-bnt-system]]
