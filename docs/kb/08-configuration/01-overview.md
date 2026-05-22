# Configuration System — Overview

**Key files:** `config/riscv_rv64.config`, `base/inc/Config.h`, `base/src/Config.cc`

## What It Is

FORCE-RISCV uses a three-tier configuration system:
1. **XML config files** (`config/*.config`) — static ISA limits, file paths, default class mappings
2. **Regression configs** (`utils/regression/config/_*_fcfg.py`) — application chain for regression runs
3. **Command-line options** — dynamic overrides (seed, instruction count, simulation flags)

## XML Config Structure

```xml
<config_file>
  <limits>
    <limit name="ThreadsLimit" value="4"/>
    <limit name="MaxInstructions" value="100000"/>
    <limit name="PhysicalAddressLimit" value="0xffffffffffff"/>
  </limits>
  <instruction_file file="riscv/arch_data/instr/g_instructions.xml"/>
  <register_file file="riscv/arch_data/reg/app_registers.xml"/>
  <choices_file file="riscv/arch_data/general/general_choices.xml"/>
  <paging_file file="riscv/arch_data/paging/sv39_paging.xml"/>
  <variable_file file="riscv/arch_data/general/variables_rv64.xml"/>
  <simulator_api_module file="riscv.handcar_cosim_wrapper"/>
  <simulator_shared_object file="utils/handcar/handcar_cosim.so"/>
  <memory_file file="riscv.memory"/>
  <default_class instruction="Instruction" addressing="BaseOffsetLoadStoreOperand"/>
</config_file>
```

## Config Files by Target

| File | Target |
|------|--------|
| `riscv_rv64.config` | Standard RV64 (default) |
| `riscv_rv32.config` | RV32 with 32-bit addressing |
| `riscv_rv64_sv39.config` | RV64 with Sv39 paging |
| `riscv-cva6.config` | CVA6 processor target |

## Key Limits

| Limit | Default | Purpose |
|-------|---------|---------|
| `MaxInstructions` | 100000 | Max instructions per run |
| `ThreadsLimit` | 4 | Threads per core |
| `CoresLimit` | 4 | Cores per chip |
| `PhysicalAddressLimit` | 0xFFFF_FFFF_FFFF | PA space size |
| `MaxPhysicalVectorLen` | 512 | VLEN in bits |
| `DependencyHistoryLimit` | 32 | Register hazard tracking depth |

## Accessing Config at Runtime

From Python:
```python
val, valid = self.getOption("option_name")
width = self.getGlobalState("AppRegisterWidth")  # 32 or 64
```

From C++:
```cpp
Config::Instance()->Limit(ELimitType::MaxInstructions);
Config::Instance()->GlobalState(EGlobalStateType::ResetPC);
```

## Related Notes

- [[../02-core-cpp-engine/22-config-system]]
- [[../03-riscv-layer/14-arch-data-xml]]
- [[../09-test-infrastructure/05-config-files]]
