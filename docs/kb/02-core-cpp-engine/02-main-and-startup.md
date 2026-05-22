# Main Entry Point and Startup Sequence

**Key files:** `riscv/src/main.cc`, `riscv/src/TopLevelResourcesRISCV.cc`, `base/src/TopLevelResources.cc`
**Key functions:** `main()`, `initialize_top_level_resources_RISCV()`, `initialize_top_level_resources()`

## What It Is

The startup sequence initializes every major subsystem before generation begins. The entry point is `riscv/src/main.cc`, which is as simple as it gets:

```cpp
int main(int argc, char* argv[]) {
    initialize_top_level_resources_RISCV(argc, argv);
    Scheduler::Initialize();
    Scheduler* master_scheduler = Scheduler::Instance();
    master_scheduler->Run();
    Dump::Instance()->DumpInfo(false);
    Scheduler::Destroy();
    destroy_top_level_resources_RISCV();
    return 0;
}
```

## Startup Flow

### Step 1: `initialize_top_level_resources_RISCV()` (`riscv/src/TopLevelResourcesRISCV.cc`)

1. Creates `ArchInfoRISCV("RiscV")` — the architecture information object that acts as a factory for all RISC-V-specific subsystems
2. Calls `PyEnvironmentRISCV::initialize_python_modules()` — registers the `EnumsRISCV` pybind11 module via `PyImport_AppendInittab()`
3. Calls base `initialize_top_level_resources(argc, argv, arch_info_objs)` — the heavy lifting
4. Registers all RISC-V-specific operand classes, paging objects, and instruction classes in the global `ObjectRegistry`

### Step 2: `initialize_top_level_resources()` (`base/src/TopLevelResources.cc`)

Initializes subsystems in strict dependency order:

1. **Logger** — logging infrastructure
2. **Random** — PRNG seeded from command line or system entropy
3. **DataStation** — data management singleton
4. **Architectures** — stores `ArchInfoBase` objects (one per ISA)
5. **Config** — parses XML config file (e.g., `riscv_rv64.config`) via pugixml; populates limits, options, global states, default classes
6. **FrontEndCall** — callback mechanism for C++ → Python calls
7. **DataFactory** — data object factory
8. **Dump** — diagnostic output manager
9. **ExceptionManager** — exception tracking during simulation
10. **Parse command line options** — `-t` (template), `-c` (config), `-s` (seed), `-l` (log), `--max-instr`, `--noiss`, etc.
11. **ObjectRegistry** — dynamic type registry (C++ → class name mapping)
12. **MemoryManager** — memory bank manager
13. **ThreadPartitionerFactory** — thread group partitioning
14. **ELF machine type set** — `Config::SetGlobalStateValue(ElfMachine, 0xF3)` for RISC-V
15. **SimAPI setup** — loads simulator shared object path from config
16. **PcSpacing** — PC alignment/spacing rules
17. **InstructionResults** — instruction results container
18. **RestoreLoopManagerRepository** — state restore loop management
19. **Python initialization** — `PyEnvironment::initialize_python()` which:
    - Registers all 13 base pybind11 modules (PyInterface, Config, Constraint, Enums, Log, MemoryTraits, RandomUtils, State, StateElement, StateTransition, ThreadDispatcher, UtilityFunctions, VirtualMemory)
    - Calls `py::initialize_interpreter()` to start the embedded Python interpreter
20. **StateTransitionManagerRepository** — state transition handler registry

### Step 3: `Scheduler::Initialize()` (`base/src/Scheduler.cc`)

Creates the singleton Scheduler, which:
- Creates a `PyInterface` instance (the C++ ↔ Python bridge)
- Reads chip/core/thread counts from Config
- Creates `ShuffledRoundRobinSchedulingStrategy` for thread scheduling
- Creates `ThreadGroupModerator` for multi-thread group management
- Creates `SemaphoreManager` and `SynchronizeBarrierManager` for thread synchronization

### Step 4: `Scheduler::Run()` (`base/src/Scheduler.cc`)

1. `mpPyInterface->RunTest()` — loads the Python template, calls `generate()`
2. `OutputTest()` — writes ELF and `.S` files

### Step 5: Cleanup

- `Dump::Instance()->DumpInfo(false)` — writes diagnostic summary
- `Scheduler::Destroy()` — releases all generators and scheduler
- `destroy_top_level_resources_RISCV()` — reverses initialization

## Related Notes

- [[03-scheduler]]
- [[21-pyinterface-and-pybind11]]
- [[22-config-system]]
- [[../03-riscv-layer/13-top-level-resources]]
