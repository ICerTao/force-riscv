# GenThreadRISCV

**Key files:** `py/riscv/GenThreadRISCV.py`
**Key classes:** `GenThreadRISCV`, `GenThreadSetupSeqRISCV`

## What It Is

`GenThreadRISCV` extends `GenThread` with RISC-V-specific thread initialization: boot region allocation, exception handler installation, address table creation, and registration of 8 state transition handlers.

## How It Works Internally

### GenThreadSetupSeqRISCV

Overrides the base setup sequence methods:

```python
class GenThreadSetupSeqRISCV(GenThreadSetupSequence):
    def setupBootRegion(self):
        size = PcConfig.get_boot_region_size()  # 0x1000
        self.genSequence("BootLoading", {"size": size})

    def setupEssentials(self):
        self.genSequence("InitialSetup")          # CSR init, register init
        self.genThread.updateVm()                 # VM state update
        self.genThread.installAddressTable()      # create address table
        if not skip_handlers:
            self.genThread.installHandlers()      # exception handlers

    def getInitialPC(self):
        return PcConfig.get_initial_pc(thread_id)  # 0x80011000 + id*0x1000000

    def getBootPC(self):
        return PcConfig.get_boot_pc(thread_id)    # 0x80000000 + id*0x100000

    def setDefaultStateTransitionHandlers(self):
        # Register 8 state transition handlers
        self.register(StateTransitionHandlerRISCV('Memory'))
        self.register(StateTransitionHandlerRISCV('VectorRegister'))
        self.register(StateTransitionHandlerRISCV('SystemRegister'))
        self.register(StateTransitionHandlerRISCV('GPR'))
        self.register(StateTransitionHandlerRISCV('VmContext'))
        self.register(StateTransitionHandlerRISCV('PrivilegeLevel'))
        self.register(StateTransitionHandlerRISCV('PC'))
        self.register(StateTransitionHandlerRISCV('FloatingPointRegister'))
```

### GenThreadRISCV Constructor

```python
class GenThreadRISCV(GenThread):
    def __init__(self, ...):
        super().__init__(...)
        self.exceptionHandlerManager = ExceptionHandlerManagerRISCV(...)
        self.exceptionsFactory = ExceptionsFactoryRISCV(...)
```

### Key Methods

```python
def installHandlers(self):
    # Run exception handler manager to generate handler code
    self.exceptionHandlerManager.generate()
    # Set system call sequence
    self.systemCallSequence = SystemCallSequenceRISCV(self)
    # Set self-hosted debug sequence
    self.selfHostedDebugSequence = SelfHostedDebugSequenceRISCV(self)

def installAddressTable(self):
    mgr = AddressTableManagerRISCV(self)
    mgr.generate()
    self.addressTableManager = mgr
```

## Related Notes

- [[../py/base/GenThread.py|03-gen-thread]]
- [[06-EnvRISCV]]
- [[12-address-table]]
- [[../05-exception-handlers/01-overview]]
