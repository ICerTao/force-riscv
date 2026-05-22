# Memory System

**Key files:** `base/inc/MemoryManager.h`, `base/src/MemoryManager.cc`, `base/inc/PhysicalPageManager.h`, `base/inc/MemoryTraits.h`, `base/inc/Data.h`
**Key classes:** `MemoryManager`, `Memory`, `MemoryBank`, `PhysicalPageManager`, `MemoryTraits`, `MemoryInitData`

## What It Is

The memory system models the physical and virtual address space of the target processor. It manages memory banks (contiguous physical address ranges), physical page allocation, memory attributes, and memory initialization data. The `MemoryManager` singleton is the central authority for all memory operations.

## How It Works Internally

### Memory Bank Model

```
Physical Address Space
 ├── MemoryBank "Default" (0x00000000 → 0xFFFFFFFFFF)
 │     ├── PhysicalPage (4KB) at 0x80000000
 │     ├── PhysicalPage (4KB) at 0x80001000
 │     └── ...
 └── MemoryBank "Peripheral" (0x10000000 → 0x1000FFFF)
```

Memory banks are defined by Python memory scripts:
```python
# py/riscv/memory.py
def configure_memory(interface):
    interface.addMemoryRange(0, 0x0, 0xFFFFFFFFFFFF)  # bank=0 (Default)
```

### MemoryManager

Singleton that owns all memory banks:
```cpp
class MemoryManager {
    map<uint32, Memory*> mBanks;               // bank ID → Memory

    void AddMemoryRange(uint32 bank, uint64 start, uint64 end);
    void ConfigureMemoryBanks();               // called from Python
    void AllocatePhysicalPage(arguments);      // reserve a page
    Memory* LookUpMemory(uint64 addr);         // find bank for address
    void OutputTest(generators, resetPC, ...); // produce ELF + .S
};
```

### Memory Bank Types (EMemBankType)

| Type | Description |
|------|-------------|
| `Default` | Standard memory (read+write+cacheable) |
| `Instruction` | Instruction memory (executable) |
| `Data` | Data memory |
| `IO` | Memory-mapped I/O |

### PhysicalPageManager

Manages physical page allocation within a bank:
- Tracks free/used pages via `ConstraintSet`
- Allocates pages with alignment requirements
- Supports page reservation and release
- Handles page splitting for large pages

### Memory Attributes

Each memory region has attributes:
- **Cacheability** — cacheable, non-cacheable, device
- **Coherence** — coherent, non-coherent
- **Permissions** — read, write, execute
- **Endianness** — little-endian (RISC-V standard)

### MemoryInitData

Initial memory contents defined in XML:
```xml
<memory_init block="BOOT_BLOCK" size="0x40">
    <data offset="0x00" value="0xDEADBEEF"/>
</memory_init>
```

### Output Pipeline

After generation, `MemoryManager::OutputTest()`:
1. Iterates through all non-empty memory banks
2. For each bank, collects instruction results from all generators
3. Writes ELF via `TestIO::WriteTestElf()` (using elfio library)
4. Writes `.S` via `TestIO::WriteTestAssembly()` (iterating through generated instructions)

## How to Use It (Python API)

```python
# Configure physical memory (in memory.py)
from riscv.MemoryBank import MemoryBankRISCV
interface.addMemoryRange(MemoryBankRISCV.DEFAULT, 0x0, 0xFFFFFFFFFFFF)

# Generate physical addresses
pa = self.genPA(Size=0x1000, Align=0x1000, Type="Cacheable", Bank="Default")

# Generate virtual addresses
va = self.genVA(Size=0x1000, Align=0x1000, Type="Cacheable",
                Range=(0x80000000, 0x90000000))

# Get free pages
pages = self.genFreePagesRange(Size=0x10000, Align=0x1000)

# Virtual memory VA for a specific PA
va = self.genVMVA(PA=0x80000000, Size=0x1000, Type="Cacheable")

# VA for a specific PA
va = self.genVAforPA(PA=0x80000000, Size=0x1000)
```

## Related Notes

- [[15-register-system]]
- [[17-virtual-memory-system]]
- [[14-constraint-system]]
- [[27-test-io-and-output]]
- [[../04-python-api/11-memory-configs]]
