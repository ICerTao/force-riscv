# Architecture Data — XML Definitions

**Key files:** `riscv/arch_data/instr/*.xml`, `riscv/arch_data/reg/*.xml`, `riscv/arch_data/general/*.xml`, `riscv/arch_data/paging/*.xml`
**Key concept:** All ISA knowledge is defined in XML, not hardcoded

## What It Is

The architecture data directory contains XML files that define the entire RISC-V ISA — instructions, registers, choices (weighted random selection trees), paging configurations, and variables. This data-driven approach means ISA changes can be made by editing XML rather than C++ code.

## File Categories

### Instruction Definitions (`arch_data/instr/`)

Files like `g_instructions.xml`, `g_instructions_rv64.xml`, `c_instructions.xml`, `v_instructions.xml`, `priv_instructions.xml`, `zfh_instructions.xml`.

Each instruction entry defines:
```xml
<instruction name="ADD" group="RV32I" class="Instruction" format="ADD rd,rs1,rs2">
    <opcode mask="0xFE00707F" value="0x00000033"/>
    <operand name="rd" type="GPR" class="RegisterOperand"/>
    <operand name="rs1" type="GPR" class="RegisterOperand"/>
    <operand name="rs2" type="GPR" class="RegisterOperand"/>
    <exclude_registers>0</exclude_registers>
</instruction>
```

Key attributes:
- `name` — Python-level instruction name (e.g., `"ADD##RISCV"`)
- `class` — C++ class to instantiate
- `format` — assembly output format string
- `opcode` — binary encoding mask + value
- `operand` — field definitions with types and classes
- `exclude_registers` — registers this instruction cannot target

### Register Definitions (`arch_data/reg/`)

Defines register files and their fields:
```xml
<register name="mstatus" size="64" class="Register" group="CSR">
    <field name="SD" bits="63" class="RegisterFieldRes0"/>
    <field name="MPP" bits="12:11" class="RegisterField"/>
    <field name="MPIE" bit="7" class="RegisterField"/>
    <field name="MIE" bit="3" class="RegisterField"/>
</register>
```

### Choice Trees (`arch_data/general/*choices*.xml` and `arch_data/reg/*choices*.xml`)

Define weighted random selection trees for registers and values:
```xml
<choice_tree name="GPR_Choices" type="Operand">
    <choice name="x5" weight="10"/>
    <choice name="x6" weight="10"/>
    <choice name="x7" weight="10"/>
    <!-- ... -->
</choice_tree>
```

### Paging Configurations (`arch_data/paging/`)

Define page table formats for Sv32, Sv39, and Sv48:
```xml
<paging mode="Sv39" levels="3">
    <level index="2" page_size="1GB" bits="38:30"/>
    <level index="1" page_size="2MB" bits="29:21"/>
    <level index="0" page_size="4KB" bits="20:12"/>
</paging>
```

### Variable Files (`arch_data/general/variables_rv64.xml`)

Define ISA-wide variables and constants used during generation.

## How XML Data is Loaded

1. Config file references XML files via `<instruction_file>`, `<register_file>`, etc.
2. `ArchInfoRISCV::LoadArchitecture()` parses all XML
3. Instruction structures populate the `InstructionSet`
4. Register definitions populate the `RegisterFile`
5. Choice trees populate `ChoicesModerator` decision trees
6. Paging configs determine available VM modes

## Related Notes

- [[13-top-level-resources]]
- [[../08-configuration/02-xml-config-files]]
- [[../10-builder-utilities/01-overview]]
