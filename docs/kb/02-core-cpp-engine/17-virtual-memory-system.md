# Virtual Memory System

**Key files:** `base/inc/VmMapper.h`, `base/inc/VmAddressSpace.h`, `base/inc/VmManager.h`, `base/inc/VmInfo.h`, `base/src/VmManager.cc`
**Key classes:** `VmMapper`, `VmAddressSpace`, `VmManager`, `VmInfo`, `VmContextParameter`

## What It Is

The virtual memory system manages virtual-to-physical address translation, page table creation, and address space management. It works alongside the physical memory system to ensure that every generated instruction operates on valid, properly mapped addresses.

## How It Works Internally

### Key Components

#### VmMapper

The core translator — converts virtual addresses to physical addresses through page table walks:

```cpp
class VmMapper {
    uint64 Translate(uint64 va);                     // VA → PA
    uint64 WalkPageTable(uint64 va, PageTable* pt);  // recursive table walk
    void MapPage(uint64 va, uint64 pa, PageSize size); // create VA→PA mapping
    bool IsMapped(uint64 va);                        // check if VA is valid
    ConstraintSet GetAvailableVARange();             // unallocated VA space
};
```

The VmMapper simulates the hardware page table walker:
1. Extract VPN (Virtual Page Number) bits from VA
2. Walk page table levels (2/3/4 depending on mode)
3. If a level is non-leaf: extract next-level PPN, check permissions
4. If a level is leaf: extract PPN, combine with page offset → PA
5. If any step fails: page fault

#### VmAddressSpace

Container for a complete virtual address space:
- One or more `PageTable` hierarchies
- VAS range (start/end virtual addresses)
- ASID (Address Space Identifier)
- Page size configuration at each level

#### VmManager

Per-thread VM manager:
- Manages multiple VAS instances (typically one per privilege level)
- Handles VM context switches (SATP write → new page table)
- Coordinates with `SavableStateManager` for state save/restore

#### VmInfo

Stores VM configuration parameters:
- Number of page table levels
- VPN bit positions for each level
- Page size options at each level
- PTE attribute bit positions

#### VmContextParameter

Tracks VM context state that must be preserved across privilege switches:
- Current SATP value
- Current privilege mode
- Active VAS pointer

### Address Translation Flow

```
Python: self.genVA(Size=0x1000, Type="Cacheable")
  → GenVirtualMemoryAgent::HandleRequest()
    → VmManager::AllocateVA(request)
      → VmMapper::FindFreeVA(Size, Constraints)
        → Walk existing page table for gaps
        → Allocate new VA in free range
      → VmMapper::MapPage(newVA, allocatedPA, pageSize)
        → Create/update PTEs at each level
        → Allocate intermediate page table pages if needed
      → Return allocated VA
```

### Paging Mode Selection

```python
# SV39 by default in RV64 config (riscv_rv64.config)
# Can be overridden:
--options "MMU=1,PagingMode=Sv48"

# Or at the template level:
self.setPEstate("PagingMode", EPagingMode.Sv39)
```

## Related Notes

- [[19-paging-system]]
- [[16-memory-system]]
- [[20-address-solving]]
- [[../03-riscv-layer/07-paging-svXX]]
