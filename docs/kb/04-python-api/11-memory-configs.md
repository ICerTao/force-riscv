# Memory Configurations

**Key files:** `py/riscv/memory.py`, `py/riscv/memory32.py`, `py/riscv/memory39.py`, `py/riscv/memory-cva6.py`, `py/riscv/MemoryBank.py`

## What It Is

Memory configuration modules define the physical memory layout for different ISA configurations. Each module exports a `configure_memory(interface)` function that registers physical memory ranges with the C++ backend.

## Memory Config Files

| File | Address Range | Use Case |
|------|--------------|----------|
| `memory.py` | `0x0` → `0xFFFF_FFFF_FFFF` | Full 48-bit RV64 physical space |
| `memory32.py` | `0x0` → `0xFFFF_FFFF` | 32-bit physical space (RV32) |
| `memory39.py` | `0x0` → `0x7FFF_FFFF_FF` | 39-bit physical space (Sv39) |
| `memory-cva6.py` | CVA6-specific ranges | CVA6 processor target |

### Example: memory.py

```python
from riscv.MemoryBank import MemoryBankRISCV

def configure_memory(interface):
    interface.addMemoryRange(
        MemoryBankRISCV.DEFAULT,   # bank = 0 (Default memory bank)
        0x0,                        # start address
        0xFFFFFFFFFFFF              # end address (48-bit physical)
    )
```

### MemoryBankRISCV

```python
# py/riscv/MemoryBank.py
class MemoryBankRISCV:
    DEFAULT = 0       # The default memory bank

    def getDefaultMemoryBank(self):
        return self.DEFAULT
```

## How Configuration is Loaded

1. Config file specifies the memory module: `<memory_file file="riscv/memory.py"/>`
2. `Env.configureMemory()` dynamically imports the module:
   ```python
   mem_module = importlib.import_module("riscv.memory")
   mem_module.configure_memory(self.interface)
   ```
3. C++ `MemoryManager` creates corresponding `MemoryBank` objects with `Memory` instances for each range

## Memory Banks and Types

Each memory range belongs to a bank (identified by integer ID). Banks can have different types (from `EMemBankType` enum):
- `Default` — standard read+write+cacheable
- `Instruction` — executable memory
- `IO` — memory-mapped I/O

## Related Notes

- [[02-sequence-class]]
- [[../02-core-cpp-engine/16-memory-system]]
- [[../08-configuration/09-memory-files]]
