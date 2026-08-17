# VM Factory and Control Blocks

**Key files:** `riscv/inc/VmFactoryRISCV.h`, `riscv/inc/VmasControlBlockRISCV.h`, `riscv/inc/VmDirectMapControlBlockRISCV.h`, `riscv/inc/VmManagerRISCV.h`
**Key classes:** `VmFactoryRISCV`, `VmasControlBlockRISCV`, `VmDirectMapControlBlockRISCV`, `VmManagerRISCV`

## What It Is

The VM factory and control blocks manage the creation and configuration of virtual memory address spaces. They handle the relationship between virtual address spaces (VAS) and physical memory, including direct-mapped and page-table-mapped configurations.

## VmFactoryRISCV

Creates all RISC-V VM subsystem objects based on the configured paging mode:

```cpp
class VmFactoryRISCV {
    VmMapper* CreateVmMapper(EPagingMode);        // VA→PA translation
    VmAddressSpace* CreateVmAddressSpace();         // Address space container
    PteAttribute* CreatePteAttribute(EPagingMode);  // PTE bit attributes
    VmManager* CreateVmManager();                   // Per-thread VM manager
    VmasControlBlock* CreateVmasControlBlock();     // Address space control
};
```

## VmasControlBlockRISCV

Controls a Virtual Memory Address Space. Each thread has one or more VAS instances, each with its own page table hierarchy. The control block manages:

- **Root page table pointer** — physical address of the top-level page table
- **Page table hierarchy** — 2/3/4 levels depending on Sv32/Sv39/Sv48
- **Virtual address range** — addressable VA range for this VAS
- **Page size configuration** — supported page sizes at each level
- **ASID** (Address Space Identifier) — for TLB tagging

## VmDirectMapControlBlockRISCV

For direct-mapped mode (no paging/Bare translation), provides:
- Identity VA = PA mapping
- No page table overhead
- Used for simpler test configurations or M-mode-only tests

## VmManagerRISCV

Per-thread VM manager extending base `VmManager`:
- Tracks multiple VAS instances (one per privilege mode typically)
- Manages page table allocation and updates
- Handles TLB-like consistency (page table modifications visible to subsequent accesses)
- Coordinates VM events with the `SavableStateManager`

## Page Table Management

The VM system manages:
1. **Page table allocation** — physical pages for page tables
2. **Page table entry creation** — setting up PTEs for VA→PA mappings
3. **Page fault handling** — generating appropriate instruction sequences for page faults
4. **Large page support** — superpages (2MB), gigapages (1GB), terapages (512GB)

## Related Notes

- [[07-paging-svXX]]
- [[../02-core-cpp-engine/17-virtual-memory-system]]
- [[../02-core-cpp-engine/19-paging-system]]
