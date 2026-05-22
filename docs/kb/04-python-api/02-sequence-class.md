# Sequence Class

**Key files:** `py/base/Sequence.py`
**Key class:** `Sequence`

## What It Is

`Sequence` is the base class for all test templates. Every `*_force.py` file defines a `MainSequence` that inherits from `Sequence` and overrides `generate()`. It provides a rich API for instruction generation, register management, address allocation, weighted random selection, and loop control.

## How It Works Internally

### Execution Flow

```python
# run() is called by the framework
def run(self, **kargs):
    if self.entryFunction:
        self.entryFunction(**kargs)       # direct function call
    else:
        self.setup(**kargs)                # optional setup
        self.generate(**kargs)             # YOUR CODE HERE
        self.cleanUp(**kargs)              # optional cleanup
```

### Core Method Delegation

All methods delegate to `self.genThread` (a `GenThread` instance):

```python
def genInstruction(self, instr_name, kargs=dict()):
    return self.genThread.genInstruction(instr_name, kargs)

def pickWeighted(self, item, kargs=dict()):
    return self.genThread.pickWeighted(item, **kargs)
```

## How to Use It

### Core Generation

```python
class MainSequence(Sequence):
    def generate(self, **kargs):
        # Generate a specific instruction
        self.genInstruction("ADD##RISCV")

        # Generate with operand constraints
        self.genInstruction("ADD##RISCV", {"rd": "x5", "rs1": "x10"})

        # Generate a named sequence (calls C++ backend)
        self.genSequence("InitialSetup")

        # Weighted random selection from instruction groups
        instr = self.pickWeighted(RV_G_instructions)
        self.genInstruction(instr)
```

### Registers

```python
# Get random registers
gprs = self.getRandomGPRs(3, exclude="x0,x2")
self.getRandomGPR(exclude="x0")
self.getRandomRegistersForAccess(reg_type="GPR", count=4)

# Read/write
val = self.readRegister("x5")
self.writeRegister("x5", 0xDEADBEEF)
self.initializeRegister("x5", 0x1234)

# Reserve (prevent generator from using)
self.reserveRegister("x5", "Used as base pointer")
self.unreserveRegister("x5")
```

### Addresses

```python
pa = self.genPA(Size=0x1000, Align=0x1000, Type="Cacheable")
va = self.genVA(Size=0x1000, Align=0x1000, Range=(0x80000000, 0x90000000))
va = self.genVMVA(PA=0x80000000, Size=0x1000)
pages = self.genFreePagesRange(Size=0x10000, Align=0x1000)
```

### State and Options

```python
val, valid = self.getOption("instruction_count")
width = self.getGlobalState("AppRegisterWidth")
self.setPEstate("PrivilegeLevel", 3)
level = self.getPEstate("PrivilegeLevel")
```

### Loop and Block Control

```python
self.beginLoop()
for i in range(10):
    self.genInstruction("ADD##RISCV")
self.endLoop()

self.beginLinearBlock()
self.genInstruction("LW##RISCV")
self.genInstruction("SW##RISCV")
self.endLinearBlock()
```

## Related Notes

- [[03-gen-thread]]
- [[08-instruction-tree]]
- [[09-choices-modifier]]
- [[../01-getting-started/05-hello-world-template]]
