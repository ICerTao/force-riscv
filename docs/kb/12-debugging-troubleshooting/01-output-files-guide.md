# Output Files Guide

**Key output:** `*.ELF`, `*.S`, `gen.log`, `sim.log`, `fpix_sim.log`

## Output Files

### `*.Default.ELF`
Binary ELF executable for RTL simulators. Contains:
- ELF header (machine type = 0xF3 for RISC-V)
- Program headers (LOAD segments)
- Section headers (code sections with physical addresses)
- Entry point = ResetPC

### `*.Default.S`
Human-readable disassembly. Format:
```
0x80011000: 00c58533  add x10, x11, x12
0x80011004: 40a60613  addi x12, x12, 1034
0x80011008: 00000517  auipc x10, 0x0
```

### `gen.log`
Generation process details:
- Config file loaded
- Instruction count per type
- Register usage statistics
- Address allocation summary
- Exception events during generation
- Warnings and errors

### `sim.log`
ISS co-simulation trace (when `--noiss` is NOT used):
- Instruction-by-instruction execution trace
- Register values before/after each instruction
- Memory reads/writes
- Exception events detected by ISS
- Mismatches between generator and ISS

### `fpix_sim.log`
FPIX post-generation trace:
- Full instruction trace with PC, disassembly, register values
- Plugin output (if plugins enabled)

## Debugging with Logs

### When generation fails
Check `gen.log` for:
- Error messages near the end
- Address shortage warnings (PC space exhausted)
- Constraint conflicts (no valid register/address found)

### When simulation mismatches
Check `sim.log` for:
- Register value mismatches (generator vs ISS)
- Exception/event mismatches
- Memory content differences

### When FPIX detects issues
Check `fpix_sim.log` for:
- Plugin warnings (dependency violations, etc.)
- Unexpected register values

## Useful CLI Options for Debugging

```bash
bin/friscv -t test.py -s 0x1        # fixed seed for reproducibility
bin/friscv -t test.py --max-instr 100  # reduce for quicker iteration
bin/friscv -t test.py --noiss       # skip ISS (faster, no sim check)
bin/friscv -t test.py --dump PageMemAttrJSON  # diagnostic dump
```

## Related Notes

- [[../01-getting-started/06-running-tests]]
- [[../02-core-cpp-engine/27-test-io-and-output]]
