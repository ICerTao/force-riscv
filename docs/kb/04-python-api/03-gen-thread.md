# GenThread

**Key files:** `py/base/GenThread.py`
**Key classes:** `GenThread`, `GenThreadSetupSequence`, `GenThreadEndSequence`

## What It Is

`GenThread` is the per-thread execution context. Each hardware thread gets one `GenThread` instance. It manages the thread's life-cycle (setup → generate → cleanUp), holds the user's main `Sequence`, and provides thread-level services like choices modification, exception handler registration, and register reservation.

## How It Works Internally

### Thread Life-Cycle

```python
class GenThread:
    def setup(self):
        # 1. Apply choices modifiers
        for mod in self.setupModifiers:
            mod.apply()
        # 2. Run genThreadInitFunc if set
        # 3. Run setup sequences
        for seq in self.setupSequences:
            seq.run()

    def generate(self):
        for seq in self.beforeSequences:
            seq.run()
        for seq in self.sequences:       # YOUR MainSequence runs here
            seq.run(**gen_thread=self)
        for seq in self.afterSequences:
            seq.run()

    def cleanUp(self):
        for seq in self.cleanUpSequences:
            seq.run()
```

### Setup Sequences

`GenThreadSetupSequence` runs during setup:
1. Set `BootPC` PE state
2. `setupBootRegion()` — allocate boot memory
3. `setupEssentials()` — initial setup, VM update, handler install
4. `setDefaultStateTransitionHandlers()` — register state transition handlers
5. Set `InitialPC` and `PC`

### Cleanup Sequences

`GenThreadEndSequence` runs during cleanup:
1. `EndOfTest` — finalize generation, flush pending requests
2. `BranchNotTaken` — generate fall-through paths for remaining branches
3. `BootLoading` — final boot-time memory initialization
4. `ThreadSummary` — per-thread generation statistics

### Key Thread Services

```python
# Choices modification
self.addChoicesModification(choices_type, tree_name, mod_dict)
self.commitModificationSet()
self.revertModificationSet()

# Exception handlers
self.registerSynchronousExceptionHandler(...)
self.registerAsynchronousExceptionHandler(...)

# Thread coordination
self.lockThreadScheduler()
self.unlockThreadScheduler()

# PE state
self.setPEstate(key, value)
self.getPEstate(key)

# Thread topology
num_chips = self.numberOfChips()
num_cores = self.numberOfCores()
num_threads = self.numberOfThreads()
```

## Related Notes

- [[04-env-class]]
- [[05-GenThreadRISCV]]
- [[02-sequence-class]]
