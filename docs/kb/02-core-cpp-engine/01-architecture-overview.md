# C++ Engine — Architecture Overview

**Key directories:** `base/inc/`, `base/src/`, `riscv/inc/`, `riscv/src/`
**Key files:** `riscv/src/main.cc`, `base/inc/Scheduler.h`, `base/inc/Generator.h`

## Two-Layer Design

The C++ engine has two layers:

- **`base/`** — ISA-agnostic framework. Provides all core abstractions: instruction lifecycle, operand resolution, weighted random choices, constraint solving, register and memory models, virtual memory management, thread scheduling. No RISC-V knowledge.

- **`riscv/`** — RISC-V-specific extensions. Each RISC-V class inherits from a base class and adds ISA-specific behavior (register naming, CSR handling, page table formats, privilege modes, vector extension, compressed instructions).

## Core Design Patterns

### Singleton: Scheduler

`Scheduler` is the top-level singleton. It owns all generators and the `PyInterface`. Created once at startup, it orchestrates the entire generation run via `Run()`:
```cpp
Scheduler::Initialize();     // create instance
Scheduler* s = Scheduler::Instance();
s->Run();                    // load template, run generation, output results
Scheduler::Destroy();
```

### Per-Thread: Generator

One `Generator` instance per hardware thread. Each generator owns a complete set of sub-systems:
- `GenPC` — program counter
- `RegisterFile` — register state
- `VmManager` — virtual memory state
- `ResourceDependence` — register hazard tracking
- `AddressTableManager` — allocated addresses
- All `GenAgent` instances (instruction, sequence, exception, VM, state)
- `ChoicesModerators` — per-thread choice weight modifications

### Agent Delegation: GenAgent Hierarchy

The generator delegates work to specialized agents. The template method pattern is:
```
ProcessRequest(GenRequest* req)
  → SetGenRequest(req)
  → HandleRequest()      // virtual — agent-specific
  → CleanUpRequest()     // virtual
```

Agent types and their responsibilities:
- `GenInstructionAgent` — single instruction generation (the core loop)
- `GenSequenceAgent` — sequence-level operations (BNT, boot, loops)
- `GenExceptionAgent` — exception injection
- `GenVirtualMemoryAgent` — page table management
- `GenStateAgent` / `GenStateTransitionAgent` — state management
- `GenCallBackAgent` — callbacks into Python
- `GenQueryAgent` — state queries from Python

## Key Data Flow

```
Python genInstruction("ADD##RISCV")
  → pybind11 → Scheduler::GenInstruction()
    → Generator::GenInstruction()
      → GenInstructionAgent::HandleRequest()
        → Instruction::Setup()    (create operands from structure)
        → Instruction::Generate() (randomly resolve operand values)
        → Instruction::Commit()   (encode opcode, write memory)
        → CommitInstruction()     (record, update dependencies)
      → (optional) StepInstruction() via ISS
```

## Class Hierarchy Summary

```
Object (root base)
  ├── Generator → GeneratorRISCV
  ├── GenAgent → GenInstructionAgent, GenSequenceAgent, GenExceptionAgent, ...
  │              GenSequenceAgent → GenSequenceAgentRISCV
  ├── Instruction → BranchInstruction, LoadStoreInstruction, ...
  │                 RetInstruction, VectorAMOInstructionRISCV, VsetvlInstruction
  ├── Operand → RegisterOperand, ImmediateOperand, AddressingOperand, ...
  │             CompressedRegisterOperandRISCV, VectorBaseOffsetLoadStoreOperandRISCV, ...
  ├── Choice → ChoiceTree, CyclicChoiceTree
  ├── Register → LargeRegister, ReadOnlyRegister, BankedRegister
  ├── Constraint → ConstraintSet, MemoryConstraint, ...
  ├── GenRequest → GenInstructionRequest, GenSequenceRequest, GenStateRequest, ...
  └── State → StateElement → MemoryStateElement, RegisterStateElement, ...
```

## Related Notes

- [[02-main-and-startup]]
- [[03-scheduler]]
- [[04-generator]]
- [[05-gen-agent-hierarchy]]
- [[../03-riscv-layer/01-GeneratorRISCV]]
