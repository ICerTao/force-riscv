# AddressTable and PcConfig

**Key files:** `py/riscv/AddressTable.py`, `py/riscv/PcConfig.py`
**Key classes:** `AddressTableRISCV`, `AddressTableManagerRISCV`

## What It Is

`AddressTableRISCV` provides a linked-list style address table in memory that exception handlers use to find recovery addresses. `PcConfig` defines all RISC-V PC-related constants.

## PcConfig

Defines all PC-related addresses and sizes:

```python
# py/riscv/PcConfig.py
def get_reset_pc():             return 0x50000000
def get_initial_pc(thread_id):  return 0x80011000 + thread_id * 0x1000000
def get_boot_pc(thread_id):     return 0x80000000 + thread_id * 0x100000
def get_reset_region_size():    return 0x40
def get_boot_region_size():     return 0x1000
def get_base_initial_pc():      return 0x80011000
def get_base_boot_pc():         return 0x80000000
def get_initial_pc_offset():    return 0x1000000   # 256MB per thread
def get_boot_pc_offset():       return 0x100000    # 1MB per thread
```

## AddressTableRISCV

Generates the address table structure in memory:

```python
class AddressTableRISCV(Sequence):
    def generate(self, **kargs):
        # Allocate memory for the address table
        # Generate code that walks the table:
        #   1. Load next entry from table
        #   2. Compare against target
        #   3. Conditional branch back if not found
        # The table_index GPR points to current table position
```

## AddressTableManagerRISCV

```python
class AddressTableManagerRISCV(Sequence):
    def generate(self, **kargs):
        table = AddressTableRISCV(self.genThread)
        table.run()
        self.genSequence("InitializeAddrTables", ...)

    def createShallowCopy(self):
        # Copy table_index to share across threads
```

## How It Works

1. During setup, `GenThreadRISCV.installAddressTable()` creates the `AddressTableManagerRISCV`
2. The manager generates an `AddressTableRISCV` sequence that allocates memory and creates the table
3. The C++ backend is notified via `genSequence("InitializeAddrTables")`
4. Exception handlers use the table to find valid recovery addresses after handling an exception

## Related Notes

- [[05-GenThreadRISCV]]
- [[06-EnvRISCV]]
- [[../05-exception-handlers/01-overview]]
