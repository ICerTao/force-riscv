# TopLevelResourcesRISCV

**Key files:** `riscv/inc/TopLevelResourcesRISCV.h`, `riscv/src/TopLevelResourcesRISCV.cc`
**Key functions:** `initialize_top_level_resources_RISCV()`, `destroy_top_level_resources_RISCV()`

## What It Is

`TopLevelResourcesRISCV` wires together all RISC-V-specific components at startup. It's the RISC-V counterpart to the base `TopLevelResources` initialization. It creates the `ArchInfoRISCV`, registers all RISC-V operands/instructions/paging objects in the global `ObjectRegistry`, and initializes RISC-V-specific Python modules.

## How It Works Internally

### Registration in ObjectRegistry

```cpp
void initialize_top_level_resources_RISCV(argc, argv) {
    // 1. Create architecture info
    vector<ArchInfoBase*> arch_info_objs;
    arch_info_objs.push_back(new ArchInfoRISCV("RiscV"));

    // 2. Initialize RISC-V Python module
    PyEnvironmentRISCV::initialize_python_modules();
    // → registers "EnumsRISCV" pybind11 module

    // 3. Base initialization (loads config, initializes Python, etc.)
    initialize_top_level_resources(argc, argv, arch_info_objs);

    // 4. Register all RISC-V operand classes
    ObjectRegistry::RegisterType<RetOperand>("RetOperand");
    ObjectRegistry::RegisterType<VsetvlAvlImmediateOperand>("VsetvlAvlImmediateOperand");
    ObjectRegistry::RegisterType<ConditionalBranchOperandRISCV>("ConditionalBranchOperandRISCV");
    ObjectRegistry::RegisterType<CompressedConditionalBranchOperandRISCV>("...");
    // ... 15+ operand types

    // 5. Register all RISC-V paging objects
    ObjectRegistry::RegisterType<PteAttributeRISCV>("PteAttributeRISCV");
    ObjectRegistry::RegisterType<VmFactoryRISCV>("VmFactoryRISCV");
    // ...

    // 6. Register all RISC-V instruction classes
    ObjectRegistry::RegisterType<RetInstruction>("RetInstruction");
    ObjectRegistry::RegisterType<VectorAMOInstructionRISCV>("VectorAMOInstructionRISCV");
    ObjectRegistry::RegisterType<VsetvlInstruction>("VsetvlInstruction");
}
```

### The ObjectRegistry

`ObjectRegistry` is the global dynamic type registry. When an XML instruction definition specifies a class name (e.g., `mClass="RetInstruction"`), the `ObjectRegistry` knows how to instantiate it:
```cpp
Instruction* instr = ObjectRegistry::TypeInstance<Instruction>(instr_struct->mClass);
```

Every RISC-V-specific class must be registered here before generation begins.

## Related Notes

- [[02-ArchInfoRISCV]]
- [[../02-core-cpp-engine/02-main-and-startup]]
- [[14-arch-data-xml]]
