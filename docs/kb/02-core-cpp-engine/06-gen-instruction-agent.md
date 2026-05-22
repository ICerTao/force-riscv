# GenInstructionAgent

**Key files:** `base/inc/GenInstructionAgent.h`, `base/src/GenInstructionAgent.cc`
**Key class:** `GenInstructionAgent : GenAgent`

## What It Is

`GenInstructionAgent` is the most critical agent — it handles single instruction generation. Every `genInstruction()` call from Python ultimately flows through this agent. It orchestrates the full instruction lifecycle: PC mapping, structure lookup, object creation, operand resolution, commit, and ISS simulation.

## How It Works Internally

### HandleRequest() — The Core Loop

```cpp
void GenInstructionAgent::HandleRequest() {
    // 1. Map current PC (ensure valid VA → PA translation)
    mpGenerator->MapPC();

    // 2. Look up instruction structure by name
    const InstructionStructure* instr_struct =
        mpGenerator->mInstructionSet->LookUpById(req->InstructionName());
    // "ADD##RISCV" → {class="Instruction", opcode=0x00000033, operands=[rd, rs1, rs2]}

    // 3. Create instruction object
    Instruction* instr = ObjectRegistry::TypeInstance<Instruction>(instr_struct->mClass);
    instr->Initialize(instr_struct);

    // 4. Setup — apply constraints from the generation request
    instr->Setup(*mpInstructionRequest, *mpGenerator);

    // 5. Generate — randomly resolve all operand values
    instr->Generate(*mpGenerator);
    //   RegisterOperand → pick random register from choice tree
    //   ImmediateOperand → pick random value within constraint range
    //   AddressingOperand → solve address via AddressSolver

    // 6. Commit — encode and record
    mpGenerator->CommitInstruction(instr, mpInstructionRequest);
}
```

### ISS Simulation Step

After commit, if simulation is enabled:

```cpp
void GenInstructionAgent::StepInstructionWithSimulation(Instruction* instr) {
    // 1. Send initial state to ISS (register values, PC, memory state)
    SendInitsToISS();

    // 2. Step the ISS by one instruction
    mpSimAPI->Step(1);

    // 3. Read back results from ISS
    UpdateRegisterFromSimulation();   // Read register file state
    UpdateMemoryFromSimulation();     // Read memory state

    // 4. Check for exceptions detected by the ISS
    if (HasExceptionEvent()) {
        // Trigger exception handler generation
        mpGenerator->InjectExceptionResponse();
    }
}
```

### Simulation Feedback Loop

If the ISS produces different results than the generator expects:
1. The mismatch is detected
2. A recovery sequence adjusts the generator state to match the ISS
3. This ensures the generated ELF will execute correctly on real hardware

### Address Space Handling

Before generating, the agent checks:
- Is there enough PC space left? (via `VmMapper`)
- Does the current PC map to a valid VA → PA?
- If address shortage: prepend address allocation requests

## Related Notes

- [[11-instruction-lifecycle]]
- [[26-simulation-api]]
- [[04-generator]]
- [[../06-handcar-cosim/06-usage-during-generation]]
