# Env Class

**Key files:** `py/base/Env.py`
**Key classes:** `Env`, `GlobalInitSequence`

## What It Is

`Env` is the global environment for a generation run. It orchestrates the creation of all `GenThread` instances, manages the global initialization (reset region, handler memory, thread groups), and coordinates multi-threaded generation through `GenThreadExecutor`.

## How It Works Internally

### GlobalInitSequence

Runs first, before any thread is created:
```python
class GlobalInitSequence(Sequence):
    def generate(self, **kargs):
        self.setupResetRegion()         # allocate reset code space
        self.allocateHandlerSetMemory()  # allocate exception handler memory
        self.setupMemoryFillPattern()    # set uninitialized memory pattern
        self.setupThreadGroup()          # partition threads into groups
```

### Env Life-Cycle

```python
class Env:
    def setup(self):
        # 1. Create all generator threads (C++ backend)
        for threadId in range(total_threads):
            self.createBackEndGenThread(threadId)     # C++ Generator
            self.createGenThread(threadId)             # Python GenThread

        # 2. Assign main sequence to each thread
        for gen_thread in self.genThreads:
            gen_thread.sequences.append(self.MainSequenceClass(gen_thread))

        # 3. Randomly choose main thread
        self.mGenMain = random.choice(self.genThreads)

    def generate(self):
        # 1. Run before sequences
        for seq in self.beforeSequences:
            seq.run()

        # 2. Main thread setup (generates exception handlers)
        self.mGenMain.setup()

        # 3. Copy handler manager and address tables to other threads
        for thread in self.otherThreads:
            thread.exceptionHandlerManager = shallow_copy(mGenMain.exceptionHandlerManager)
            thread.addressTableManager = shallow_copy(mGenMain.addressTableManager)

        # 4. Notify C++ to start multi-threaded execution
        self.executor.executeGenThreads(self.genThreads)

        # 5. Run after sequences + summary
        for seq in self.afterSequences:
            seq.run()
        self.genSequence("Summary")
```

### Class Selection

The template can override default classes:
```python
EnvClass = EnvRISCV                                     # default
EnvClass = MyCustomEnv                                   # custom

# Inside Env.__init__:
self.defaultGenClass = GenThreadRISCV
self.defaultSeqClass = MainSequence
self.defaultInitSeqClass = GlobalInitSeqRISCV
```

## Related Notes

- [[03-gen-thread]]
- [[05-GenThreadRISCV]]
- [[06-EnvRISCV]]
