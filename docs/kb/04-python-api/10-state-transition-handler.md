# StateTransitionHandler

**Key files:** `py/base/StateTransitionHandler.py`
**Key class:** `StateTransitionHandler`

## What It Is

`StateTransitionHandler` manages pre-condition and post-condition state for instruction generation. When the generator needs to reach a specific state (e.g., "register x5 must contain value 0x1234"), the handler generates instructions to achieve that state. It processes `StateElement` objects from the C++ backend, each describing a required state for one entity (register, memory, privilege level, PC, VM context).

## StateElement Types

| Type | Description |
|------|-------------|
| `Memory` | Set memory contents at specific addresses |
| `VectorRegister` | Set vector register values |
| `SystemRegister` | Set CSR values |
| `GPR` | Set general-purpose register values |
| `FloatingPointRegister` | Set floating-point register values |
| `VmContext` | Set virtual memory context (page tables, SATP) |
| `PrivilegeLevel` | Set privilege mode (U/S/M) |
| `PC` | Set program counter |

## How It Works Internally

```python
class StateTransitionHandler(Sequence):
    def processStateElements(self, aStateElems):
        for elem in aStateElems:
            self.processStateElement(elem)

    def processStateElement(self, aStateElem):
        # Override to handle specific state element types
        # Default implementation handles common patterns

    def initializeMemoryBlock(self, aMemBlockPtrIndex, aStateElems):
        # Allocate virtual memory block
        # Fill with StateElement values
        # Set a GPR to point to the block
        # Handle endianness ordering

    def getArbitraryGprs(self, aGprCount, aExclude):
        # Get GPRs that can be freely used during transition
        # Excludes reserved registers and the exclude list
```

## RISC-V Handlers

`GenThreadSetupSeqRISCV` registers 8 handlers:
```python
self.register(StateTransitionHandlerRISCV('Memory'))
self.register(StateTransitionHandlerRISCV('VectorRegister'))
self.register(StateTransitionHandlerRISCV('SystemRegister'))
self.register(StateTransitionHandlerRISCV('GPR'))
self.register(StateTransitionHandlerRISCV('VmContext'))
self.register(StateTransitionHandlerRISCV('PrivilegeLevel'))
self.register(StateTransitionHandlerRISCV('PC'))
self.register(StateTransitionHandlerRISCV('FloatingPointRegister'))
```

## Related Notes

- [[05-GenThreadRISCV]]
- [[../02-core-cpp-engine/18-state-and-transition]]
