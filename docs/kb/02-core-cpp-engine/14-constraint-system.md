# Constraint System

**Key files:** `base/inc/Constraint.h`, `base/src/Constraint.cc`, `base/inc/ConstraintUtils.h`, `base/inc/MemoryConstraint.h`, `base/inc/PageTableConstraint.h`
**Key classes:** `Constraint`, `ConstraintSet`, and multiple subclasses

## What It Is

Constraints define allowed value ranges and conditions for generation decisions. Every subsystem that needs "within this range" or "not in this set" logic uses the constraint system. Address allocation, register selection, operand value ranges, and memory mapping all rely on constraints.

## How It Works Internally

### Core Constraint Model

```cpp
// A single Constraint is a boolean test on a value
class Constraint {
    virtual bool IsAllowed(uint64 value) const = 0;
    virtual void ApplyConstraintSet(const ConstraintSet& set) = 0;
};

// ConstraintSet is a collection of constraints with set operations
class ConstraintSet {
    void AddRange(uint64 low, uint64 high);     // Include range
    void SubRange(uint64 low, uint64 high);     // Exclude range
    void AddValue(uint64 value);                 // Include single value
    void SubValue(uint64 value);                 // Exclude single value
    bool Contains(uint64 value) const;
    bool IsEmpty() const;
    uint64 GetRandomValue() const;              // Randomly pick within constraints
    ConstraintSet Intersect(const ConstraintSet& other) const;
    ConstraintSet Union(const ConstraintSet& other) const;
};
```

### Constraint Subclass Hierarchy

| Constraint Type | Used For |
|----------------|----------|
| `MemoryConstraint` | Physical memory address ranges; which memory banks are visible |
| `OperandConstraint` | Which registers/immediates are allowed for a given operand |
| `InstructionConstraint` | Which instructions are allowed in the current context |
| `AddressConstraint` | Address range constraints for load/store targets |
| `VmConstraint` | Virtual memory address ranges; page table address ranges |
| `ReservationConstraint` | Excluding reserved memory/register ranges from selection |
| `PageTableConstraint` | Constraints on page table entries |
| `BaseOffsetConstraint` | Base+offset style address constraints (load/store) |
| `AluImmediateConstraint` | Immediate value constraints for ALU instructions |

### Address Constraint Solving

The most complex use of constraints is address solving. When `AddressingOperand::Generate()` runs, it:

1. Starts with all physical memory as the available range
2. Subtracts reserved regions (page table memory, boot code, exception handlers)
3. Intersects with user-specified target ranges (if provided)
4. Filters for required memory attributes (cacheable, executable, etc.)
5. Randomly picks an address from the remaining range
6. For virtual memory: ensures the VA maps to a valid PA through the page table

### Constraint Resolution Stack

Constraints can be layered:

```
Global constraints (from config)
  → Per-thread constraints (from Python template)
    → Per-instruction constraints (from genInstruction parameters)
      → Per-operand constraints (from operand overrides)
```

Each layer can only restrict further (intersection), never expand.

## How to Use It (Python API)

```python
# Physical address constraints
pa = self.genPA(Size=0x1000, Align=0x1000, Type="Cacheable", Bank="Default")

# Virtual address with constraint
va = self.genVA(Size=0x1000, Align=0x1000, Type="Cacheable",
                Range=(0x80000000, 0x90000000))

# Custom constraint set
from Constraint import ConstraintSet
cs = ConstraintSet()
cs.addRange(0x80000000, 0x90000000)
cs.subRange(0x80100000, 0x80101000)  # exclude a region
pa = self.genPA(Size=0x1000, ConstraintSet=cs)
```

## Related Notes

- [[12-operand-system]]
- [[20-address-solving]]
- [[13-choices-system]]
- [[16-memory-system]]
