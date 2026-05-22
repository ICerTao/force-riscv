# FPIX — Post-Generation Execution Engine

**Key files:** `fpix/riscv/src/main.cc`, `fpix/inc/SimThread.h`, `fpix/inc/PluginInterface.h`
**Key concepts:** Binary execution, plugin architecture, event hooks

## What It Is

FPIX is a separate binary execution engine that runs **after** instruction generation. It loads the generated ELF, simulates instruction execution in-order, and produces `fpix_sim.log` with a full instruction-by-instruction trace showing register and memory values. It supports a **plugin architecture** for custom analysis behaviors.

FPIX is built separately from the main generator: `make fpix` produces `fpix/bin/fpix_riscv`.

## How It Works Internally

### Architecture

```
ELF file → SimLoader → SimThread → instruction loop
                           ↓
                     PluginManager
                      ├── ApiDump          (log API calls)
                      ├── RegDepCounter    (count register dependencies)
                      └── RegDependsChecker (verify dependency tracking)
```

### Simulation Loop

```cpp
// fpix/src/simulate.cc
void simulate() {
    SimThread thread;
    thread.LoadELF(elf_path);
    while (!thread.IsDone()) {
        thread.StepOne();
        // Invoke plugins at each hook point
        plugin_mgr->InvokeHooks(EHookType::PostInstruction, &thread);
    }
    thread.WriteLog("fpix_sim.log");
}
```

### Plugin System

Plugins register for hooks and receive callbacks at specific events:
- **PreInstruction** — before each instruction executes
- **PostInstruction** — after each instruction executes
- **MemoryAccess** — on load/store operations
- **RegisterAccess** — on register read/write
- **ExceptionEvent** — when exceptions occur

### Built-in Plugins

| Plugin | Purpose |
|--------|---------|
| `ApiDump` | Logs all API calls to file for debugging |
| `RegDepCounter` | Counts register dependency events |
| `RegDependsChecker` | Verifies dependency tracking correctness |

## How to Use It

```bash
# Run FPIX on a generated ELF
fpix/bin/fpix_riscv output/regression/test_force/00000/test_force.Default.ELF

# With config file
fpix/bin/fpix_riscv --cfg fpix/config/riscv_rv64.config <ELF>
```

Output: `fpix_sim.log` — instruction-by-instruction trace with PC, disassembly, and register values.

## Related Notes

- [[../01-getting-started/06-running-tests]]
- [[../06-handcar-cosim/01-overview]]
- [[../12-debugging-troubleshooting/01-output-files-guide]]
