# Test I/O and Output Pipeline

**Key files:** `base/inc/TestIO.h`, `base/src/TestIO.cc`, `base/inc/Dump.h`, `base/inc/ImageIO.h`, `base/inc/Record.h`
**Key classes:** `TestIO`, `Dump`, `ImageIO`, `RecordArchive`

## What It Is

The output pipeline converts generated instructions from in-memory data structures into standard binary formats — ELF executables and disassembly text files. It also produces diagnostic logs (gen.log, sim.log) and optional memory images.

## How It Works Internally

### Output Flow

After `Scheduler::Run()` completes generation:
```cpp
Scheduler::OutputTest() {
    // 1. Write ELF + .S per memory bank
    MemoryManager::Instance()->OutputTest(mGenerators, resetPC, elfMachineType);
    // 2. Optional: write register/memory image
    if (config->OutputImage())
        MemoryManager::Instance()->OutputImage();
}
```

### ELF Output (TestIO::WriteTestElf)

Uses the bundled `elfio` library (`3rd_party/inc/elfio/`):

```cpp
void TestIO::WriteTestElf(const string& elfPath, ...) {
    ELFIO::elfio writer;

    // Create ELF header
    writer.create(ELFCLASS64, ELFDATA2LSB);       // 64-bit, little-endian
    writer.set_os_abi(ELFOSABI_NONE);
    writer.set_type(ET_EXEC);                      // Executable
    writer.set_machine(0xF3);                      // EM_RISCV
    writer.set_entry(resetPC);                     // Entry point

    // Create sections from memory contents
    for each physical page in the memory bank:
        ELFIO::section* sec = writer.sections.add(page_name);
        sec->set_type(SHT_PROGBITS);
        sec->set_flags(SHF_ALLOC | SHF_EXECINSTR);
        sec->set_data(page_data, page_size);
        sec->set_address(page_physical_address);
}
```

### .S Disassembly (TestIO::WriteTestAssembly)

Iterates through all generated instructions and formats assembly text:

```cpp
void TestIO::WriteTestAssembly(generators, asmPath) {
    // Collect all instructions from all generators
    for each generator:
        ThreadInstructionResults* results = generator->GetInstructionResults();
        for each (PA, Instruction*) pair in results:
            string asm_text = instr->AssemblyText();
            // Assembly text is formatted as:
            //   0x80011000: 00c58533  add     x10, x11, x12
            WriteLine(asmPath, FormatAddress(pa) + " " + asm_text);
}
```

`AsmText` (`base/inc/AsmText.h`) formats each instruction using the format string from its `InstructionStructure`:
```
"ADD rd,rs1,rs2" → "add x10, x11, x12"
```

### Diagnostic Output (Dump)

`Dump` provides human-readable diagnostics:
- Instruction count per type
- Register usage statistics
- Memory region summaries
- Exception/event logs
- Page table layout information

### Record System (RecordArchive)

`RecordArchive` logs every generation action for debugging:
- Which registers were allocated
- What addresses were solved
- Which choices were made
- Exception events and handler invocations

## Output File Summary

| File | Content | Producer |
|------|---------|----------|
| `*.Default.ELF` | Binary ELF for RTL simulators | `TestIO::WriteTestElf` |
| `*.Default.S` | Human-readable disassembly | `TestIO::WriteTestAssembly` |
| `gen.log` | Generation process log | `Log` + `Dump` |
| `sim.log` | Simulation execution trace | `SimAPI` step logging |
| `fpix_sim.log` | FPIX post-generation trace | FPIX engine |
| `*.Registers.img` | Register state snapshot | `ImageIO` (optional) |
| `*.Memory.img` | Memory state snapshot | `ImageIO` (optional) |

## Related Notes

- [[03-scheduler]]
- [[16-memory-system]]
- [[../12-debugging-troubleshooting/01-output-files-guide]]
