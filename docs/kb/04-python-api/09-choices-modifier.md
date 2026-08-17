# ChoicesModifier

**Key files:** `py/base/ChoicesModifier.py`
**Key class:** `ChoicesModifier`

## What It Is

`ChoicesModifier` allows dynamic modification of the weighted random selection trees at runtime. It can bias generation toward specific instructions, registers, values, or behaviors by changing the weights in the choice trees.

## Five Modification Types

| Method | Type ID | Target |
|--------|---------|--------|
| `modifyOperandChoices` | 0 | Instruction operands (which registers, immediates) |
| `modifyRegisterFieldValueChoices` | 1 | Register field values |
| `modifyPagingChoices` | 2 | Paging behavior (page sizes, modes) |
| `modifyGeneralChoices` | 3 | Generic decisions (privilege level, exception types) |
| `modifyDependenceChoices` | 4 | Instruction dependency patterns |

## How to Use It

### Defining a Modifier

```python
from base.ChoicesModifier import ChoicesModifier

class MyModifier(ChoicesModifier):
    def update(self, **kwargs):
        # Bias toward specific registers
        self.modifyRegisterFieldValueChoices("GPR", {"x5": 100, "x10": 100})
        # Bias toward specific instructions
        self.modifyOperandChoices("Instruction", {"ADD##RISCV": 50})
        # Bias toward specific page sizes
        self.modifyPagingChoices("PageSize", {"4KB": 100, "2MB": 1})

# Apply in GenThread setup
mod = MyModifier(gen_thread)
mod.apply()  # calls update() then commitSet()
```

### Lifecycle Management

```python
# Apply modifier (auto-commits)
mod.apply(**params)

# Manual commit/revert
cid = mod.commitSet()    # push changes, get commit ID
# ... generation with modified weights ...
mod.revert(cid)          # restore original weights

# Multiple commit levels
cid1 = mod.commitSet()   # first set of changes
cid2 = mod.commitSet()   # second set of changes
mod.revert(cid2)         # revert to after cid1
mod.revert(cid1)         # revert to original
```

### Registration in Setup

```python
class GenThreadRISCV(GenThread):
    def __init__(self, ...):
        self.setupModifiers = [MyModifier(self)]
```

## Related Notes

- [[02-sequence-class]]
- [[../02-core-cpp-engine/13-choices-system]]
