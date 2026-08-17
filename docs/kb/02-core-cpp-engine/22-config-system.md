# Config System

**Key files:** `base/inc/Config.h`, `base/src/Config.cc`, `base/inc/Variable.h`
**Key classes:** `Config` (singleton), `ConfigParser`, `Variable`

## What It Is

`Config` is a singleton that holds all parsed configuration from the XML config file. It stores limits, option values, global state values, file paths, and the variable system. It is initialized early in the startup sequence and is read-only during generation.

## How It Works Internally

### Config File Loading

```cpp
void Config::LoadConfigFile(const string& cfg_file) {
    pugi::xml_document doc;
    doc.load_file(cfg_file.c_str());
    ConfigParser parser;
    doc.traverse(parser);
}
```

### ConfigParser — XML Walk

`ConfigParser` extends `pugi::xml_tree_walker` and dispatches based on XML element name:

| XML Element | Action |
|-------------|--------|
| `<instruction_file file="..."/>` | `ArchInfo::AddInstructionFile(file)` |
| `<register_file file="..."/>` | `ArchInfo::AddRegisterFile(file)` |
| `<choices_file file="..."/>` | `ArchInfo::AddChoicesFile(file)` |
| `<paging_file file="..."/>` | `ArchInfo::AddPagingFile(file)` |
| `<variable_file file="..."/>` | `ArchInfo::AddVariableFile(file)` |
| `<simulator_api_module file="..."/>` | Sets SimulatorApiModule |
| `<simulator_shared_object file="..."/>` | Sets SimulatorDLL path |
| `<limit name="X" value="Y"/>` | `mLimits[ELimitType] = Y` |
| `<memory_file file="..."/>` | Sets memory config module filename |
| `<bnt_file file="..."/>` | Sets BNT sequence module |
| `<default_class key="X" value="Y"/>` | Operand type → class mapping |

### Stored Data

```cpp
class Config {
    map<ELimitType, uint64> mLimits;          //  e.g., MaxInstructions → 100000
    map<string, uint64> mOptionValues;         //  e.g., "num_cores" → 4
    map<EGlobalStateType, uint64> mGlobalStateValues; // ResetPC, ElfMachine, etc.
    bool mOutputAssembly;                      //  produce .S file?
    bool mOutputImage;                         //  produce memory image?
    bool mDoSimulate;                          //  run ISS simulation?
    uint32 mNumChips, mNumCores, mNumThreads;  //  PE counts
    string mTestTemplate, mConfigFile, mMemoryFile;
};
```

### Key Limits

| Limit | Default | Description |
|-------|---------|-------------|
| `MaxInstructions` | 100000 | Max instructions per generation run |
| `ThreadsLimit` | 4 | Max threads per core |
| `CoresLimit` | 4 | Max cores per chip |
| `ChipsLimit` | 32 | Max chips |
| `PhysicalAddressLimit` | 0xFFFF_FFFF_FFFF | Physical address space size |
| `DependencyHistoryLimit` | 32 | Register dependency tracking depth |
| `BranchNotTakenLimit` | 3 | Max consecutive BNT branches |
| `MaxPhysicalVectorLen` | 512 | Vector register width in bits |
| `MaxVectorElementWidth` | 64 | Max vector element width |

### Variable System

The `Variable` class provides runtime-queryable key-value pairs loaded from XML:
```xml
<variable name="PagingMode" value="Sv39"/>
```

Variables are accessed from Python via:
```python
mode = self.getOption("PagingMode")
```

## How to Use It

Config is loaded automatically. From Python, access via:
```python
val, valid = self.getOption("option_name")
val = self.getGlobalState("AppRegisterWidth")  # 32 or 64
```

From CLI, override with:
```bash
bin/friscv --cfg config/riscv_rv32.config --max-instr 50000 --noiss
```

## Related Notes

- [[02-main-and-startup]]
- [[../08-configuration/01-overview]]
