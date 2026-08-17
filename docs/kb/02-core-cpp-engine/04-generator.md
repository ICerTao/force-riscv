# Generator

**Key files:** `base/inc/Generator.h`, `base/src/Generator.cc`, `riscv/inc/GeneratorRISCV.h`, `riscv/src/GeneratorRISCV.cc`
**Key classes:** `Generator` (base), `GeneratorRISCV` (RISC-V)

## What It Is

`Generator` is the per-thread generation control hub. One instance exists for each hardware thread. It owns all sub-systems needed to generate instructions for that thread, and is the central dispatch point for all generation requests. `GeneratorRISCV` extends it with RISC-V-specific behavior (register naming, instruction spacing, privilege mode handling).

## How It Works Internally

### Owned Subsystems

Each Generator owns these per-thread subsystems:

| Subsystem | Description |
|-----------|-------------|
| `GenRequestQueue` | Pending generation requests (FIFO) |
| `ThreadInstructionResults` | Record of all generated instructions |
| `RecordArchive` | Archive of instruction generation records |
| `RegisterFile` | Register state (values, initialization, reservation) |
| `VmManager` | Virtual memory manager (page tables, VA→PA mapping) |
| `GenPC` | Program counter with alignment/spacing |
| `GenMode` | Generator mode flags (exception, loop, filler, speculative, ...) |
| `ChoicesModerators` | Per-thread choice tree weight modifications |
| `BootOrder` | Boot sequence ordering |
| `ReExecutionManager` | State save/restore/compare loop management |
| `ResourceDependence` | Register read/write hazard tracking |
| `ExceptionRecordManager` | Exception event tracking during simulation |
| `GenConditionSet` | Condition flag management |
| `PageRequestRegulator` / `AddressFilteringRegulator` | Page and address management |
| `BntHookManager` / `BntNodeManager` | Branch-not-taken code generation |
| `AddressTableManager` | Address table tracking |
| `MemoryManager` (shared) | Memory banks and physical memory |
| `SimAPI` (shared) | ISS interface for co-simulation |
| `mAgents[EGenAgentType]` | All GenAgent instances |

### Pure Virtual Methods (subclass must implement)

```
InstructionSpace()     → minimum bytes between instruction streams (36 for RV64)
BntReserveSpace()      → space reserved for BNT patches (36 for RV64)
BntMinSpace()          → minimum for compressed instruction (4 for RV64C)
GetConditionFlags()    → condition flag mapping
GetGPRName(index)      → "x" + to_string(index) for RISC-V
GetGPRExcludes()       → "0" for RISC-V (x0 is always zero)
AddArchImageThreadInfo() → thread info for arch image output
OperandTypeCompatible()  → operand type compatibility check
```

### Core Generation Flow

```cpp
void Generator::GenInstruction(GenInstructionRequest* instr_req, string& rec_id) {
    mpGenRequestQueue->StartRound();      // mark queue position
    mpGenRequestQueue->PrependRequest(instr_req); // insert instruction request

    while (mpGenRequestQueue->IsPending()) {
        GenRequest* req = mpGenRequestQueue->PopFront();
        ProcessGenRequest(req);           // dispatch to appropriate agent
    }
}
```

### ProcessGenRequest — Request Dispatch

```cpp
void Generator::ProcessGenRequest(GenRequest* req) {
    // Check if enough PC space exists (via VmMapper)
    // If not, push back and wait; if yes, dispatch:
    mAgents[req->GenAgentType()]->ProcessRequest(req);
}
```

### CommitInstruction — Record and Advance

```cpp
void Generator::CommitInstruction(Instruction* instr, GenInstructionRequest* req) {
    if (instr->HasPreambleRequests()) {
        // Complex instructions may need pre/post-amble requests
        // (e.g., load register before using it as operand)
        // These are inserted back into the request queue
        PrependRequests(instr->PostambleRequests());
        CommitRequest(req);          // mark request done
        PrependRequests(instr->PreambleRequests());
    } else {
        CommitInstructionFinal(instr);
    }
}

void Generator::CommitInstructionFinal(Instruction* instr) {
    instr->Commit(*this);                            // encode opcode → memory
    mpThreadInstructionResults->Commit(this, instr); // record instruction
    mpDependence->Commit();                          // update hazard tracking
    // If simulation enabled:
    gen_instr_agent->StepInstruction(instr);          // step ISS
    instr->CleanUp();
}
```

## GeneratorRISCV Extensions

`GeneratorRISCV` (`riscv/inc/GeneratorRISCV.h`) adds:

- Constructor uses `-1ull` PC alignment mask (64-bit address space)
- `Setup()` calls `Generator::Setup()` then looks up the `privilege.MODE` register field for privilege mode awareness
- `InstructionSpace()` returns 36 (minimum bytes between instruction streams)
- `AdvancePC()` advances PC by 4 bytes (standard RISC-V instruction width)
- `RegisterUpdateSystem()` checks if a register write affects current VM regime

## Related Notes

- [[03-scheduler]]
- [[05-gen-agent-hierarchy]]
- [[11-instruction-lifecycle]]
- [[15-register-system]]
- [[17-virtual-memory-system]]
- [[../03-riscv-layer/01-GeneratorRISCV]]
