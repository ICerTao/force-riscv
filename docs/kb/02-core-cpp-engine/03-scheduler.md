# Scheduler

**Key files:** `base/inc/Scheduler.h`, `base/src/Scheduler.cc`
**Key classes:** `Scheduler` (singleton)

## What It Is

`Scheduler` is the top-level singleton that orchestrates the entire generation run. It owns all generators (one per hardware thread), the `PyInterface` bridge, and all thread coordination primitives. It is the single coordination point between the Python test template and the C++ generation engine.

## How It Works Internally

### Owned Subsystems

```
Scheduler
  ├── PyInterface*                  → C++ ↔ Python bridge
  ├── SchedulingStrategy*           → ShuffledRoundRobin (default)
  ├── ThreadGroupModerator*         → thread group partitioning
  ├── SemaphoreManager*             → cross-thread semaphores
  ├── SynchronizeBarrierManager*    → cross-thread barriers
  └── map<uint32, Generator*>       → one Generator per threadId
```

### Run() Flow

```cpp
void Scheduler::Run() {
    mpPyInterface->RunTest();    // 1. Execute Python test template
    OutputTest();                // 2. Write ELF + .S output
}
```

### `PyInterface::RunTest()` — Python Execution

`base/src/PyInterface.cc`:
1. `SetupModulePaths(template_path)` — adds template directory and `py/` paths to `sys.path`
2. `LoadTestTemplate(template_path)` — uses `importlib.import_module()` to load the `*_force.py` file
3. `GenerateTemplate(template_obj)` — extracts `EnvClass`, `GenThreadClass`, `MainSequenceClass` from the module; creates the `Env` object; calls:
   - `env.configureMemory(memfile)` — physical memory range setup
   - `Scheduler::ConfigureMemoryBanks()` — C++ memory bank creation
   - `env.setup()` — creates all generator threads
   - `env.configureChoicesModifier()` — if present
   - `env.generate()` — **runs the test**, calling MainSequence.generate() for each thread

### `OutputTest()` — Binary Output

```cpp
void Scheduler::OutputTest() {
    MemoryManager::Instance()->OutputTest(mGenerators, reset_pc, elf_machine_type);
    if (config->OutputImage())
        MemoryManager::Instance()->OutputImage();
}
```

`MemoryManager::OutputTest()` produces one ELF + one `.S` file per memory bank.

### Generator Thread Management

```cpp
void Scheduler::CreateGeneratorThread(uint32 threadId) {
    // Creates a GeneratorRISCV via ArchInfoRISCV::CreateGenerator()
}
```

Thread IDs are globally unique across chips/cores/threads. The scheduling strategy decides which threads run when.

### API Routing

All front-end calls route through the Scheduler to the correct Generator:

```cpp
const std::string Scheduler::GenInstruction(uint32 threadId, GenInstructionRequest* req, ...) {
    mGenerators[threadId]->GenInstruction(req, record_id);
}
```

## How to Use It

Not directly user-facing. Called by `main()`. Understanding the flow is valuable for:
- Debugging startup failures (which step of initialization fails)
- Understanding threading behavior (how many generators are created)
- Tracing how Python API calls reach C++

## Related Notes

- [[02-main-and-startup]]
- [[04-generator]]
- [[21-pyinterface-and-pybind11]]
- [[28-threading-and-scheduling]]
- [[27-test-io-and-output]]
