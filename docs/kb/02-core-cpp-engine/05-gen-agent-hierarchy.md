# GenAgent Hierarchy

**Key files:** `base/inc/GenAgent.h`, `base/inc/GenInstructionAgent.h`, `base/inc/GenSequenceAgent.h`, `base/inc/GenExceptionAgent.h`, `base/inc/GenVirtualMemoryAgent.h`, `base/inc/GenStateAgent.h`, `base/inc/GenStateTransitionAgent.h`, `base/inc/GenCallBackAgent.h`, `base/inc/GenQueryAgent.h`
**Key classes:** `GenAgent`, + 8 concrete subclasses

## What It Is

`GenAgent` is the abstract base for all generation agents. The agent pattern delegates specific generation tasks from the `Generator` to specialized handler classes. Each agent type handles a different category of `GenRequest`.

## Agent Types

| Agent | Request Type | Responsibility |
|-------|-------------|----------------|
| `GenInstructionAgent` | `GenInstructionRequest` | Single instruction generation: Setup → Generate → Commit → Simulate |
| `GenSequenceAgent` | `GenSequenceRequest` | Sequence-level ops: BNT, boot loading, end-of-test, restore loops, register reload |
| `GenExceptionAgent` | `GenExceptionRequest` | Exception injection during generation |
| `GenVirtualMemoryAgent` | `GenVirtualMemoryRequest` | Page table setup, VA/PA allocation, VM context management |
| `GenStateAgent` | `GenStateRequest` | State queries and updates from Python |
| `GenStateTransitionAgent` | `GenStateTransitionRequest` | Pre/post-condition state transitions |
| `GenCallBackAgent` | `GenCallBackRequest` | Callbacks from C++ into Python |
| `GenQueryAgent` | `GenQueryRequest` | General-purpose queries from Python |

RISC-V extensions:
- `GenSequenceAgentRISCV` extends `GenSequenceAgent`
- `GenExceptionAgentRISCV` extends `GenExceptionAgent`

## Template Method Pattern

Every agent follows the same pattern:

```cpp
class GenAgent : public Object {
    virtual void HandleRequest() = 0;     // Subclass implements
    virtual void CleanUpRequest() {}      // Optional cleanup

    void ProcessRequest(GenRequest* req) {
        SetGenRequest(req);               // Store request, update state
        HandleRequest();                  // Agent-specific logic
        CleanUpRequest();                 // Clean up
    }

    Generator* mpGenerator;               // Owning generator
    GenRequest* mpGenRequest;             // Current request being processed
};
```

## How Dispatch Works

`Generator::ProcessGenRequest()` uses the request's `GenAgentType()` to select the right agent:

```cpp
void Generator::ProcessGenRequest(GenRequest* req) {
    mAgents[req->GenAgentType()]->ProcessRequest(req);
}
```

Each request type has a unique `EGenAgentType` enum value. The generator pre-creates all agent instances in its constructor and stores them in the `mAgents` map.

## GenSequenceAgent — The Most Complex Agent

`GenSequenceAgent` (`base/src/GenSequenceAgent.cc`) dispatches to many sub-handlers based on sequence type:

| Sequence Type | Handler |
|---------------|---------|
| `CommitInstruction` | Commits a pending instruction |
| `LoadRegister` | Loads a value into a register |
| `BootLoading` | Boot-time memory loading |
| `BranchNotTaken` | Generates fall-through code after branches |
| `ProcessBntNode` | Generates BNT node target code |
| `ReExecution` | State save/restore for self-checking loops |
| `BeginRestoreLoop` / `EndRestoreLoop` | Begin/end a restore loop |
| `SaveRestoreState` | Save state for later comparison |
| `UpdatePeState` | Update processing element state |
| `ReloadRegister` | Reload register from initial value |
| `EndOfTest` | End-of-test summary and cleanup |
| `Summary` | Generation summary statistics |

## Related Notes

- [[04-generator]]
- [[06-gen-instruction-agent]]
- [[07-gen-sequence-agent]]
- [[../03-riscv-layer/10-exception-generation]]
