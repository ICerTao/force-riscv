# Choices System — Weighted Random Selection

**Key files:** `base/inc/Choices.h`, `base/src/Choices.cc`, `base/inc/ChoicesModerator.h`, `base/inc/ChoicesFilter.h`
**Key classes:** `Choice`, `ChoiceTree`, `CyclicChoiceTree`, `ChoicesSet`, `ChoicesModerator`

## What It Is

The Choices system provides weighted random selection for every decision the generator makes — which register to use, which immediate value, which instruction variant, which memory address range. This is the engine's "randomization" core. Instead of uniform randomness, it uses weighted probability distributions that can be dynamically modified at runtime.

## How It Works Internally

### Choice Tree Structure

```
ChoiceTree (non-leaf)
  ├── Choice "x5"  weight=10      → 10/30 chance
  ├── Choice "x10" weight=15      → 15/30 chance
  └── Choice "x15" weight=5       → 5/30 chance

ChoiceTree → CyclicChoiceTree (variant: cycles through children equally)
```

Each node returns a `Choice*` from `Choose()`:
- `ChoiceTree::Choose()` — weighted random selection among children
- `CyclicChoiceTree::Choose()` — round-robin sequential selection

### Choices Types (EChoicesType)

| Type | Description |
|------|-------------|
| `OperandChoices` | Which operands (registers, immediates) to use for each instruction field |
| `RegisterFieldValueChoices` | What values to assign to register fields (CSR fields, control bits) |
| `PagingChoices` | Paging mode selection, page size selection |
| `GeneralChoices` | Generic decisions (privilege level, exception types) |
| `DependenceChoices` | Instruction dependence patterns (RAW, WAR, WAW probabilities) |

### ChoicesModerator — Dynamic Weight Modification

Each thread has a `ChoicesModerator` that can dynamically adjust weights at runtime:

```
XML-defined default weights
  → ChoicesModerator applies filters
    → ChoicesFilter modifies weights (multiply, set, override)
      → Final weighted selection
```

Filters can:
- **Multiply** weight by a factor
- **Set** weight to a specific value
- **Override** existing choices entirely
- **Add** new choices to a tree

Changes are transactional: `commitModificationSet()` applies a set of changes atomically, `revertModificationSet()` rolls back.

### Loading from XML

Choice trees are defined in XML files (e.g., `riscv/arch_data/reg/choices.xml`) and loaded at startup via the config file's `<choices_file>` entries. Example XML:

```xml
<choice_tree name="GPR_Choices" type="Operand">
  <choice name="x5" weight="10"/>
  <choice name="x10" weight="10"/>
  <choice name="x15" weight="10"/>
</choice_tree>
```

## How to Use It (Python API)

### pickWeighted — Direct Selection

```python
# Use an instruction group from instruction_tree.py
instr = self.pickWeighted(RV_G_instructions)
self.genInstruction(instr)

# Custom weighted dict
instr = self.pickWeighted({"ADD##RISCV": 10, "SUB##RISCV": 5, "SLL##RISCV": 3})
self.genInstruction(instr)
```

### ChoicesModifier — Modify Probabilities

```python
class MyModifier(ChoicesModifier):
    def update(self, **kwargs):
        # Bias toward specific registers
        self.modifyRegisterFieldValueChoices("GPR", {"x5": 100, "x10": 100})
        # Bias toward specific instructions
        self.modifyOperandChoices("Instruction", {"ADD##RISCV": 50})

# Apply in setup
mod = MyModifier(gen_thread)
mod.apply()
```

## Related Notes

- [[11-instruction-lifecycle]]
- [[12-operand-system]]
- [[../04-python-api/08-instruction-tree]]
- [[../04-python-api/09-choices-modifier]]
