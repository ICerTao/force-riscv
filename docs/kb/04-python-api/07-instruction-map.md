# InstructionMap

**Key files:** `py/base/InstructionMap.py`, `py/base/ItemMap.py`
**Key classes:** `InstructionMap`, `ItemMap`

## What It Is

`InstructionMap` wraps a Python dictionary of instruction names → weights, making it a first-class object that can be used as a dictionary key. This enables **nested weighted selection trees** — you can create a top-level group that contains sub-groups, each with their own weights.

## How It Works Internally

```python
class ItemMap(SortableObject):
    def __init__(self, name, item_map):
        self.mItemMap = item_map      # dict of name → weight

    def pickWeighted(self, gen_thread):
        return gen_thread.pickWeighted(self.mItemMap)

    def getPermutated(self, gen_thread):
        return gen_thread.getPermutated(self.mItemMap)

    def substract(self, other_item_map):
        # Return new ItemMap with items not in other_item_map
        ...

class InstructionMap(ItemMap):
    def itemType(self):
        return "Instruction"
```

## How to Use It

### Basic Weighted Map

```python
ADD_weighted = InstructionMap("ALU_instructions", {
    "ADD##RISCV": 10,
    "SUB##RISCV": 5,
    "SLL##RISCV": 3,
})
instr = self.pickWeighted(ADD_weighted)  # 10/18 chance ADD, 5/18 SUB, 3/18 SLL
```

### Nested Trees (Hierarchical Selection)

```python
# First level: choose between groups
RV_C_map = InstructionMap("C_extension", {
    ALU_Int_C_map: 10,       # Pick from compressed ALU group
    BranchJump_C_map: 10,    # Pick from compressed branch group
    LDST_C_map: 10,          # Pick from compressed load/store group
})

# Using it: first picks a group, then picks an instruction within that group
instr = self.pickWeighted(RV_C_map)
```

### Other Operations

```python
# Get a randomized permutation of items
permuted = instruction_map.getPermutated(self.genThread)

# Subtract (remove items present in another map)
available = all_instrs.substract(already_used)
```

## Related Notes

- [[08-instruction-tree]]
- [[02-sequence-class]]
