# Initial Setup — Boot Sequence and CSR Initialization

**Key files:** `riscv/inc/InitialSetupRISCV.h`, `riscv/src/InitialSetupRISCV.cc`, `riscv/inc/BootOrderRISCV.h`, `riscv/src/BootOrderRISCV.cc`
**Key classes:** `InitialSetupRISCV`, `BootOrderRISCV`

## What It Is

The initial setup subsystem handles boot-time initialization of the RISC-V processor state. It generates the instruction sequences that execute at reset, setting up CSRs, page tables, exception vectors, and other architectural state before the main test code begins execution.

## How It Works Internally

### InitialSetupRISCV

Generates the "InitialSetup" sequence, which runs once per thread at the beginning of generation:

1. **CSR Initialization** — writes initial values to all CSRs:
   - `mstatus` — set MPP (Machine Previous Privilege), MIE, FS/VS states
   - `satp` — set paging mode and root page table address
   - `mtvec` / `stvec` — set trap vector base addresses
   - `medeleg` / `mideleg` — configure exception/interrupt delegation
   - `pmpcfg` / `pmpaddr` — configure physical memory protection

2. **Register Initialization** — initializes all GPRs and FPRs:
   - Random initialization based on `RegisterInitPolicy`
   - Register reservation (protect ABI registers, handler scratch registers)
   - Stack pointer setup

3. **VM Setup** — if paging is enabled:
   - `setupRootPageTable()` — allocate and initialize root page table
   - Map initial memory regions (boot code, handler memory, test memory)
   - Set `satp` to enable paging

### BootOrderRISCV

Controls the order of boot operations based on privilege mode and build options:
- Which CSRs get initialized first
- Whether to skip boot code (`SkipBootCode` option)
- Page table initialization ordering

### SetupRootPageTableRISCV

Allocates the root page table and sets up initial page table entries:
1. Allocates a physical page for the root page table
2. Sets up identity mapping for boot code (VA = PA)
3. Maps handler memory regions
4. Configures initial page table attributes

## Boot Region Layout

```
0x80000000 + thread_id * 0x100000  → Boot code region
0x80011000 + thread_id * 0x1000000 → Initial PC (start of test code)
0x50000000                         → Reset PC
```

`PcConfig` (`py/riscv/PcConfig.py`) defines these addresses:
- `get_reset_pc()` → `0x50000000`
- `get_initial_pc(thread_id)` → `0x80011000 + thread_id * 0x1000000`
- `get_boot_pc(thread_id)` → `0x80000000 + thread_id * 0x100000`

Each thread gets 256MB of address space for its initial region.

## Related Notes

- [[02-ArchInfoRISCV]]
- [[07-paging-svXX]]
- [[../04-python-api/12-address-table]]
- [[../04-python-api/06-EnvRISCV]]
