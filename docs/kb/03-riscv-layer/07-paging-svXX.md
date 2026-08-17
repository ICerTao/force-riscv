# Paging — Sv32, Sv39, Sv48

**Key files:** `riscv/inc/VmFactoryRISCV.h`, `riscv/inc/PteAttributeRISCV.h`, `riscv/inc/VmInfoRISCV.h`, `riscv/src/VmFactoryRISCV.cc`, `riscv/arch_data/paging/*.xml`
**Key classes:** `VmFactoryRISCV`, `PteAttributeRISCV`, `VmInfoRISCV`

## What It Is

The RISC-V paging system implements the three standard RISC-V virtual memory schemes: **Sv32** (2-level, 32-bit, 4KB/4MB pages), **Sv39** (3-level, 39-bit, 4KB/2MB/1GB pages), and **Sv48** (4-level, 48-bit, 4KB/2MB/1GB/512GB pages). The paging mode is selected via configuration and controls how virtual addresses are translated to physical addresses during instruction generation.

## Page Table Hierarchy

### Sv32 (RV32 only)
```
VA[31:22] → Level 1 PTE → PPN[1] (4MB superpage)
VA[21:12] → Level 0 PTE → PPN[0] (4KB page)
```

### Sv39 (RV64)
```
VA[38:30] → Level 2 PTE → PPN[2] (1GB gigapage)
VA[29:21] → Level 1 PTE → PPN[1] (2MB megapage)
VA[20:12] → Level 0 PTE → PPN[0] (4KB page)
```

### Sv48 (RV64)
```
VA[47:39] → Level 3 PTE → PPN[3] (512GB terapage)
VA[38:30] → Level 2 PTE → PPN[2] (1GB gigapage)
VA[29:21] → Level 1 PTE → PPN[1] (2MB megapage)
VA[20:12] → Level 0 PTE → PPN[0] (4KB page)
```

## PTE (Page Table Entry) Attributes

Each PTE is 8 bytes (64-bit) containing:

| Bit(s) | Name | Purpose |
|--------|------|---------|
| 0 | V | Valid |
| 1 | R | Readable |
| 2 | W | Writable |
| 3 | X | Executable |
| 4-6 | U | User-accessible |
| 5 | G | Global mapping |
| 6 | A | Accessed (set by hardware) |
| 7 | D | Dirty (set by hardware) |
| 10-19 | PPN[0] | Physical page number (lower bits) |
| 28-53 | PPN[1] | Physical page number (upper bits) |

`PteAttributeRISCV` manages these attribute bits with subclasses for each paging mode.

## VmFactoryRISCV

Creates the appropriate paging objects based on mode:
```cpp
VmMapper* VmFactoryRISCV::CreateVmMapper(EPagingMode mode);
PteAttribute* VmFactoryRISCV::CreatePteAttribute(EPagingMode mode);
VmasControlBlock* VmFactoryRISCV::CreateVmasControlBlock(EPagingMode mode);
```

## SATP Register

The `satp` CSR controls paging:
```
satp[63:60] = MODE   (0=bare, 8=Sv39, 9=Sv48)
satp[59:44] = ASID
satp[43:0]  = PPN    (root page table physical address)
```

For Sv32, `satp[31] = MODE` (0=bare, 1=Sv32), `satp[30:22] = ASID`, `satp[21:0] = PPN`.

## Configuration

Paging mode is selected via:
1. Config file `<paging_file>` entries (e.g., `riscv/arch_data/paging/sv39_paging.xml`)
2. Generator options (e.g., `--options "MMU=1"`)
3. Python API: `self.setPEstate("PagingMode", <mode>)`

## Related Notes

- [[08-vm-factory-control-blocks]]
- [[../02-core-cpp-engine/17-virtual-memory-system]]
- [[../02-core-cpp-engine/19-paging-system]]
