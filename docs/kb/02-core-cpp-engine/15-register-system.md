# Register System

**Key files:** `base/inc/Register.h`, `base/src/Register.cc`, `riscv/inc/RegisterRISCV.h`, `riscv/src/RegisterRISCV.cc`
**Key classes:** `PhysicalRegister`, `RegisterField`, `Register`, `RegisterFile`, `RegisterInitPolicy`, `RegisterReserver`

## What It Is

The register system models all processor registers (GPRs, FPRs, CSRs, vector registers) at both the physical and logical levels. It handles register initialization, value tracking, randomized value selection, register reservation, and reload from ISS simulation state.

## How It Works Internally

### Three-Level Model

```
RegisterFile (container)
  └── Register (logical register, e.g., "x5")
        └── RegisterField (logical field, e.g., "x5[63:0]")
              └── BitField (physical mapping)
                    └── PhysicalRegister (bits + attributes)
```

### PhysicalRegister

The lowest level — holds raw bits:
- `mValue` / `mMask` — current value and validity mask
- `mInitialValue` / `mInitMask` — value at reset/initialization
- `mResetValue` / `mResetMask` — hardware reset value
- `mSize` — width in bits
- `mIndex` — register index
- `mAttributes` — properties (read-only, write-only, RAZWI, etc.)

Subclasses:
- `LinkedPhysicalRegister` — shares backing storage with another physical register (for wide registers)
- `PhysicalRegisterRazwi` — Read-As-Zero Writes-Ignored
- `ConfigureRegister` — configuration register with special semantics

### RegisterField

Maps a logical name to one or more `BitField` objects:
```cpp
class RegisterField {
    vector<BitField*> mBitFields;  // physical bit ranges
    uint64 Value() const;          // raw value
    void SetValue(uint64);         // write
    void ReloadValue();            // reload from initial/reset value
    void Initialize(uint64 value); // set initial value
    void InitializeFieldRandomly();// randomize from choice tree
};
```

### Register

A named logical register containing one or more fields:
```cpp
class Register {
    string mName;                  // e.g., "x5", "f10", "mstatus"
    vector<RegisterField*> mFields;
    uint64 Value() const;
    void SetValue(uint64);
    void InitializeRandomly();
};

// Subclasses:
// LargeRegister — register wider than 64 bits (e.g., vector registers)
// ReadOnlyRegister → ReadOnlyZeroRegister — always returns 0 (e.g., x0)
// BankedRegister → SelectorBankedRegister — register banking (e.g., SP)
// RegisterNoAlias — register that doesn't alias with any other
```

### RegisterFile

The container for all registers in a thread:
```cpp
class RegisterFile {
    map<string, Register*> mRegisters;           // name → Register
    map<string, PhysicalRegister*> mPhysicalRegs; // name → PhysicalRegister

    void LoadRegisterFiles();                    // from XML
    void Setup();                                // initialize all registers
    Register* RegisterLookup(const string& name);
    void InitializeRegister(const string& name, uint64 value);
    void InitializeRegisterRandomly(const string& name);
    vector<string> GetRandomRegisters(uint32 count, const string& type, const string& exclude);
};
```

### RegisterInitPolicy

Controls how registers are initialized before generation:
- **Random** — randomize all writable registers
- **Zero** — set to zero
- **Reset** — set to hardware reset values
- **Custom** — user-specified initial values

### RegisterReserver

Prevents the generator from using specific registers. Useful for:
- Dedicating registers as address pointers
- Reserving scratch registers for exception handlers
- Protecting critical state (like `sp`, `gp`, `tp`)

```python
self.reserveRegister("x5", "Used as base pointer")
# ... generation won't use x5 ...
self.unreserveRegister("x5")
```

## How to Use It (Python API)

```python
# Read/write registers
val = self.readRegister("x5")
self.writeRegister("x5", 0xDEADBEEF)

# Random register selection
gprs = self.getRandomGPRs(3, exclude="x0,x2,x3")  # get 3 random GPRs
gpr  = self.getRandomGPR(exclude="x0")             # get 1 random GPR

# Initialize registers
self.initializeRegister("x5", 0x1234)
self.randomInitializeRegister("x10")

# Reserve registers (prevent generator from using them)
self.reserveRegister("x5", "My description")
self.reserveRegister("x6", "My description")
# ... generation ...
self.unreserveRegister("x5")
self.unreserveRegister("x6")
```

## Related Notes

- [[16-memory-system]]
- [[11-instruction-lifecycle]]
- [[12-operand-system]]
- [[../03-riscv-layer/05-RegisterRISCV]]
