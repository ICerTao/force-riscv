# ArchInfoRISCV

**Key files:** `riscv/inc/ArchInfoRISCV.h`, `riscv/src/ArchInfoRISCV.cc`
**Key classes:** `ArchInfoRISCV : ArchInfoBase`

## What It Is

`ArchInfoRISCV` is the RISC-V implementation of `ArchInfoBase`. It acts as the **architecture factory** — the single class that knows how to create all RISC-V-specific subsystem objects. When `Scheduler` needs a new thread generator, it calls `ArchInfoRISCV::CreateGenerator()`. When the VM system needs page table attributes, it calls `ArchInfoRISCV::CreatePteAttribute()`.

`ArchInfoRISCV` is created at startup in `initialize_top_level_resources_RISCV()`:
```cpp
arch_info_objs.push_back(new ArchInfoRISCV("RiscV"));
```

## How It Works Internally

### Factory Methods

`ArchInfoRISCV` overrides all pure virtual factory methods from `ArchInfoBase`:

| Factory Method | Creates |
|---------------|---------|
| `CreateGenerator()` | `GeneratorRISCV` |
| `CreatePteAttribute()` | `PteAttributeRISCV` (Sv32/Sv39/Sv48 variants) |
| `CreateVmManager()` | `VmManagerRISCV` |
| `CreateVmInfo()` | `VmInfoRISCV` |
| `CreateGenSequenceAgent()` | `GenSequenceAgentRISCV` |
| `CreateInstructionConstraint()` | `InstructionConstraintRISCV` |
| `CreateOperandConstraint()` | `OperandConstraintRISCV` |
| `CreateRegisterInitPolicy()` | `RegisterInitPolicyRISCV` |
| `CreateBootOrder()` | `BootOrderRISCV` |
| `CreateSwitchPrivilegeSolver()` | `SwitchPrivilegeSolverRISCV` |

### Instruction and Register Loading

Manages the loading of RISC-V instruction and register XML definitions:
- `AddInstructionFile()` / `AddRegisterFile()` — paths to XML files (from config)
- `LoadArchitecture()` — parses all XML, populates instruction set and register definitions

### ISA-Specific Data

Provides RISC-V constants and mappings:
- Register indices: GPR (0-31), FPR (0-31), CSR addresses
- Instruction encoding: opcode masks, field positions
- Paging modes: Sv32 (2-level), Sv39 (3-level), Sv48 (4-level)
- Exception codes: instruction page fault, load page fault, store page fault, etc.

## How to Use It

Not directly user-facing. The single instance is created at startup. All RISC-V-specific behavior flows through this factory. To add a new RISC-V extension, you'd register new objects through the `ArchInfoRISCV` instance in `TopLevelResourcesRISCV`.

## Related Notes

- [[01-GeneratorRISCV]]
- [[07-paging-svXX]]
- [[13-top-level-resources]]
- [[14-arch-data-xml]]
