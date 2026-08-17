# Instruction Lifecycle

**Key files:** `base/inc/Instruction.h`, `base/src/Instruction.cc`, `riscv/inc/InstructionRISCV.h`, `riscv/src/InstructionRISCV.cc`
**Key classes:** `Instruction`, `InstructionStructure`, `InstructionSet`

## What It Is

`Instruction` models a single generated instruction from definition through to committed bytes in memory. It follows a strict lifecycle: Initialize → Setup → Generate → Commit → CleanUp. Each instruction instance is transient — created for one generation operation, then destroyed.

## How It Works Internally

### Lifecycle Phases

```cpp
// 1. CREATE: Look up instruction structure by name
const InstructionStructure* instr_struct = mInstructionSet->LookUpById("ADD##RISCV");

// 2. INSTANTIATE: Create instruction object via ObjectRegistry
Instruction* instr = ObjectRegistry::TypeInstance<Instruction>(instr_struct->mClass);

// 3. INITIALIZE: Create operands from the instruction structure
instr->Initialize(instr_struct);
// Reads the structure's operand list and creates the appropriate Operand subclasses

// 4. SETUP: Apply constraints from the generation request
instr->Setup(request, generator);
// Applies user-specified operand overrides, data constraints, targeting info

// 5. GENERATE: Randomly resolve all operand values
instr->Generate(generator);
// Each operand resolves its value through the Choices system:
//   - RegisterOperand → random register from weighted choice tree
//   - ImmediateOperand → random value within constraint bounds
//   - AddressingOperand → addresses solved via AddressSolver
//   - BranchOperand → target PC calculated

// 6. COMMIT: Encode opcode, write to memory
instr->Commit(generator);
// Assembles the final binary encoding: opcode + operand field values
// Writes instruction bytes to current PC location in memory

// 7. CLEAN UP: Release resources
instr->CleanUp();
// Deregisters registers, releases address table entries
```

### Instruction Structure

Each instruction type is defined in XML (e.g., `riscv/arch_data/instr/g_instructions.xml`) and loaded at startup. The `InstructionStructure` captures:
- `mClass` — C++ class name (e.g., `"BranchInstruction"`, `"LoadStoreInstruction"`)
- `mFormat` — assembly format string
- `mOpcode` — opcode field layout
- `mOperandStructures` — list of operand definitions
- `mExcludedRegisters` — registers this instruction cannot use

### Instruction Subclass Hierarchy

```
Instruction (base)
  ├── BranchInstruction         → conditional/unconditional branches
  ├── LoadStoreInstruction      → memory load/store
  │     └── VectorAMOInstructionRISCV → vector atomic memory ops
  ├── SystemCallInstruction     → ECALL/EBREAK
  ├── PartialWriteInstruction   → instructions that partially write a register
  ├── UnpredictStoreInstruction → store with unpredictable source
  ├── RetInstruction            → RISC-V return (JALR x0, ra, 0)
  ├── VsetvlInstruction         → RISC-V vector set length
```

### Pre/Post-Amble Requests

Some instructions need setup before or cleanup after generation. For example, a load instruction might need a base register loaded with the target address first. The preamble/postamble mechanism pushes these back into the request queue:

```
Generator::CommitInstruction(instr, req):
  if instr->HasPreambleRequests():
    PrependRequest(PostambleRequests)   → processed AFTER commit
    CommitRequest(req)                 → mark instruction done
    PrependRequest(PreambleRequests)    → processed BEFORE next instruction
```

### InstructionResults

After commit, each instruction is recorded in `ThreadInstructionResults`, organized by physical address. This enables:
- `.S` disassembly output (iterate through all committed instructions)
- Instruction count statistics (by type, by thread)
- Verification of generation output

## How to Use It

Not directly user-facing in C++. From Python, instructions are generated via:
```python
self.genInstruction("ADD##RISCV")                       # random operands
self.genInstruction("ADD##RISCV", {"rd": "x5"})          # constrain destination
self.genInstruction("LD##RISCV", {"LSTarget": {...}})    # constrain address
```

## Related Notes

- [[12-operand-system]]
- [[13-choices-system]]
- [[20-address-solving]]
- [[../03-riscv-layer/03-InstructionRISCV]]
