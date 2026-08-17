# PyInterface and pybind11 Bindings

**Key files:** `base/inc/PyInterface.h`, `base/src/PyInterface.cc`, `base/inc/py_modules/PyPyInterface.h`, `base/src/PyEnvironment.cc`, `riscv/src/PyEnvironmentRISCV.cc`
**Key classes:** `PyInterface`, `PyEnvironment`, and 14 pybind11 modules

## What It Is

`PyInterface` is the bridge between the C++ engine and Python test templates. Every Python API call (`genInstruction`, `pickWeighted`, `genPA`, etc.) crosses through this bridge via pybind11. It also manages the Python interpreter lifecycle and test template loading.

## How It Works Internally

### Module Registration (PyEnvironment)

Before the Python interpreter starts, 14 C++ modules are registered:

```cpp
// base/src/PyEnvironment.cc
void PyEnvironment::initialize_python() {
    PyImport_AppendInittab("PyInterface", PyInit_PyInterface);
    PyImport_AppendInittab("Config", PyInit_Config);
    PyImport_AppendInittab("Constraint", PyInit_Constraint);
    PyImport_AppendInittab("Enums", PyInit_Enums);
    PyImport_AppendInittab("Log", PyInit_Log);
    PyImport_AppendInittab("MemoryTraits", PyInit_MemoryTraits);
    PyImport_AppendInittab("RandomUtils", PyInit_RandomUtils);
    PyImport_AppendInittab("State", PyInit_State);
    PyImport_AppendInittab("StateElement", PyInit_StateElement);
    PyImport_AppendInittab("StateTransition", PyInit_StateTransition);
    PyImport_AppendInittab("ThreadDispatcher", PyInit_ThreadDispatcher);
    PyImport_AppendInittab("UtilityFunctions", PyInit_UtilityFunctions);
    PyImport_AppendInittab("VirtualMemory", PyInit_VirtualMemory);
    py::initialize_interpreter();  // Start Python!
}

// riscv/src/PyEnvironmentRISCV.cc — additional RISC-V module
void PyEnvironmentRISCV::initialize_python_modules() {
    PyImport_AppendInittab("EnumsRISCV", PyInit_EnumsRISCV);
}
```

### PyInterface — Template Loading and Execution

```cpp
void PyInterface::RunTest() {
    SetupModulePaths(template_path);     // Add dirs to sys.path
    LoadTestTemplate(template_path);     // importlib.import_module()
    GenerateTemplate(template_obj);      // Extract and run the template
}
```

**GenerateTemplate** extracts the three required module-level variables:
```cpp
void PyInterface::GenerateTemplate(py::object template_module) {
    auto EnvClass = template_module.attr("EnvClass");
    auto GenThreadClass = template_module.attr("GenThreadClass");
    auto MainSequenceClass = template_module.attr("MainSequenceClass");

    mEnvObject = EnvClass(this);
    mEnvObject.attr("configureMemory")(memfile_module);
    mpScheduler->ConfigureMemoryBanks();
    mEnvObject.attr("setup")();
    mEnvObject.attr("generate")();  // ← THIS runs the actual test!
}
```

### PyPyInterface Module — C++ → Python API

`base/inc/py_modules/PyPyInterface.h` defines the `PYBIND11_MODULE(PyInterface, ...)` module, which exports class `"Interface"` with all these methods:

**Generation:**
- `genInstruction(threadId, instrName, params)` → record_id
- `genSequence(threadId, sequenceType, params)`

**Memory:**
- `initializeMemory(...)`, `addMemoryRange(...)`, `subMemoryRange(...)`

**Addresses:**
- `genPA(...)`, `genVA(...)`, `genVMVA(...)`, `genVAforPA(...)`, `genFreePagesRange(...)`

**Registers:**
- `getRandomRegisters(...)`, `reserveRegister(...)`, `readRegister(...)`, `writeRegister(...)`, `initializeRegister(...)`

**State:**
- `query(...)`, `stateRequest(...)`, `getPEstate(...)`, `setPEstate(...)`

**Threading:**
- `partitionThreadGroup(...)`, `setThreadGroup(...)`, `lockThreadScheduler(...)`, `synchronizeWithBarrier(...)`

**Other:**
- `sample(...)`, `getOption(...)`, `exceptionRequest(...)`, `virtualMemoryRequest(...)`,
  `genSemaphore(...)`, `beginStateRestoreLoop(...)`, `endStateRestoreLoop(...)`

### ThreadContext Safety

Most methods use `py::call_guard<ThreadContext>()` which acquires a per-thread GIL-safe lock. This ensures multi-threaded generation can safely call back into C++ from multiple Python threads simultaneously.

### Callback: C++ → Python

`FrontEndCall` provides the reverse direction — C++ can call Python for:
- Custom exception handler methods
- State transition handler callbacks
- User-defined sequence callbacks

## Related Notes

- [[03-scheduler]]
- [[04-generator]]
- [[../04-python-api/02-sequence-class]]
