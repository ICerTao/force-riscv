# EnumsRISCV

**Key files:** `riscv/inc/EnumsRISCV.h`, `riscv/src/EnumsRISCV.cc`, `riscv/inc/py_modules/PyEnumsRISCV.h`
**Key concept:** All RISC-V-specific enum types exposed to Python

## What It Is

`EnumsRISCV` defines all RISC-V-specific enumeration types used by both C++ and Python code. This is the largest enum file in the project (~70KB). The enums are exposed to Python through the `EnumsRISCV` pybind11 module (`PyEnumsRISCV.h`).

## Key Enum Groups

### Instruction Enums

| Enum | Values |
|------|--------|
| `EInstructionType` | R, I, S, B, U, J, R4, C, V, etc. |
| `EInstructionGroupType` | Integer, FloatingPoint, Vector, Compressed, Privileged, Atomic, System |
| `ERiscVInstruction` | One enum value per RISC-V instruction (hundreds) |

### Register Enums

| Enum | Values |
|------|--------|
| `ERegisterType` | GPR, FPR, VECREG, CSR |
| `ERegisterFieldType` | General, Control, Status, Config |
| `EPrivilegeLevel` | User (0), Supervisor (1), Machine (3) |
| `ESecurityState` | Default |

### Memory Enums

| Enum | Values |
|------|--------|
| `EMemBankType` | Default, Instruction, Data, IO |
| `EPagingMode` | Bare (no paging), Sv32, Sv39, Sv48 |
| `EPageSize` | 4KB, 2MB, 1GB, 512GB |
| `EMemoryAttributeType` | Cacheable, NonCacheable, Device |

### Operand Enums

| Enum | Values |
|------|--------|
| `EOperandTypeRISCV` | GPR, FPR, VECREG, Imm, SysReg |
| `EAddressingModeRISCV` | BaseOffset, BaseIndex, PcRelative, Register |

### Exception Enums

| Enum | Values |
|------|--------|
| `EExceptionType` | InstructionFault, LoadFault, StoreFault, IllegalInstr, Ecall, Ebreak |
| `EInterruptType` | MachineTimer, MachineExternal, SupervisorTimer, SupervisorExternal |

### Vector Enums

| Enum | Values |
|------|--------|
| `EVecElementWidth` | 8, 16, 32, 64 |
| `EVecLengthMultiplier` | 1, 2, 4, 8 |
| `EVecMaskType` | Unmasked, Masked (v0.t) |

## Python Exposure

The `EnumsRISCV` pybind11 module (`riscv/inc/py_modules/PyEnumsRISCV.h`) exposes:
- `EMemBankType` — used in memory configuration scripts
- `EPagingMode` — used to query/set paging mode

These are imported in Python as:
```python
from EnumsRISCV import EMemBankType, EPagingMode
```

## How to Use It

In Python test templates:
```python
from EnumsRISCV import EMemBankType
# Used indirectly through the API
interface.addMemoryRange(EMemBankType.Default, 0x0, 0xFFFFFFFFFFFF)
```

In C++:
```cpp
#include "EnumsRISCV.h"
// Used throughout the riscv/ layer for type dispatch
```

## Related Notes

- [[../02-core-cpp-engine/21-pyinterface-and-pybind11]]
- [[09-initial-setup]]
- [[12-vector-extension]]
