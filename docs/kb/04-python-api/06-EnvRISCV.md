# EnvRISCV

**Key files:** `py/riscv/EnvRISCV.py`
**Key classes:** `EnvRISCV`, `GlobalInitSeqRISCV`

## What It Is

`EnvRISCV` extends `Env` with RISC-V-specific global initialization. It configures the reset PC, allocates exception handler memory, and partitions threads for multi-threaded generation.

## How It Works Internally

### GlobalInitSeqRISCV

```python
class GlobalInitSeqRISCV(GlobalInitSequence):
    def setupResetRegion(self):
        reset_pc = PcConfig.get_reset_pc()              # 0x50000000
        size = PcConfig.get_reset_region_size()          # 0x40
        self.setGlobalState("ResetPC", reset_pc)
        if not self.getOption("SkipBootCode"):
            self.genSequence("ResetLoading", {"size": size})

    def allocateHandlerSetMemory(self):
        # Allocate 0x2000*3 bytes for handler sets
        # Exclude boot region and thread initial PC regions
        self.genPA(Size=0x2000 * 3, Type="Cacheable",
                   ConstraintSet=exclusion_set)

    def setupThreadGroup(self):
        self.partitionThreadGroup("Random", group_num=1)
```

### EnvRISCV Class

```python
class EnvRISCV(Env):
    def __init__(self, interface):
        super().__init__(interface)
        self.defaultInitSeqClass = GlobalInitSeqRISCV
        self.addThreadSplitterSequence()

    def addThreadSplitterSequence(self):
        # Appends ThreadSplitterSequence to afterSequences
        # Handles multi-thread instruction stream splitting
        self.afterSequences.append(
            ThreadSplitterSequence(self, num_cores, num_threads))
```

## Related Notes

- [[../py/base/Env.py|04-env-class]]
- [[05-GenThreadRISCV]]
- [[12-address-table]]
- [[../03-riscv-layer/09-initial-setup]]
