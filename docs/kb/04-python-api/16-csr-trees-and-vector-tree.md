# CSR Trees and Vector Tree

**Key files:** `py/DV/riscv/trees/csr_trees.py`, `py/DV/riscv/trees/vector_tree.py`

## What It Is

These files extend `instruction_tree.py` with CSR and vector instruction groupings.

## CSR Trees (`csr_trees.py`)

CSRs are grouped by privilege level and access type:

```python
# User-mode CSRs
User_RW_CSRs = {"ustatus": 10, "uie": 10, "utvec": 10, ...}
User_RO_CSRs = {"ucause": 5, "utval": 5, "uip": 5, ...}

# Supervisor-mode CSRs
Supervisor_RW_CSRs = {"sstatus": 10, "stvec": 10, "sscratch": 10, "sepc": 10, ...}
Supervisor_RO_CSRs = {"scause": 5, "stval": 5, "sip": 5, ...}

# Machine-mode CSRs
Machine_RW_CSRs = {"mstatus": 10, "mtvec": 10, "mscratch": 10, "mepc": 10, ...}
Machine_RO_CSRs = {"mcause": 5, "mtval": 5, "mip": 5, ...}
```

Each CSR name maps to a weight for weighted random selection.

## Vector Tree (`vector_tree.py`)

Vector instructions are grouped by function:

| Group | Examples |
|-------|----------|
| `vinteger_instructions` | vadd, vsub, vand, vor, vxor, vsll, vsrl, vsra |
| `vfloat_instructions` | vfadd, vfsub, vfmul, vfdiv, vfsqrt |
| `vpermutation_instructions` | vrgather, vcompress, vslideup, vslidedown |
| `vmask_instructions` | vmand, vmnand, vmor, vmxor, vmsbf, vmsif |
| `vfixedpoint_instructions` | vsadd, vssub, vaadd, vasub, vsmul |
| `vreduction_instructions` | vredsum, vredand, vredor, vredmin |
| `vldst_instructions` | vle8, vse8, vlse32, vsse64, vlxei8, vsxei16 |

Each group is an `InstructionMap` wrapping a dict of instruction name → weight.

## How to Use

```python
from DV.riscv.trees.csr_trees import Machine_RW_CSRs, Supervisor_RW_CSRs
from DV.riscv.trees.vector_tree import vfloat_instructions

# Pick a random CSR
csr = self.pickWeighted(Machine_RW_CSRs)
self.genInstruction("CSRRW##RISCV", {"csr": csr})

# Pick a random vector instruction
vec_instr = self.pickWeighted(vfloat_instructions)
self.genInstruction(vec_instr)
```

## Related Notes

- [[08-instruction-tree]]
- [[../03-riscv-layer/12-vector-extension]]
