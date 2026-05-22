# Extending FORCE-RISCV — Overview

## Extension Points

### Adding New Instructions
1. Define instruction in XML (`riscv/arch_data/instr/`)
2. Run `instruction_builder` to generate C++ code
3. If special behavior needed: create a new `Instruction` subclass, register in `TopLevelResourcesRISCV`
4. Add to `instruction_tree.py` with weights
5. Add XML file path to config `<instruction_file>` entry

### Adding New Registers/CSRs
1. Define register in XML (`riscv/arch_data/reg/`)
2. Run `register_builder` to generate C++ code
3. Add to config `<register_file>` entry

### Creating New Test Sequences
```python
from base.Sequence import Sequence

class MySequence(Sequence):
    def generate(self, **kargs):
        # Your generation logic here
        self.genInstruction("ADD##RISCV")
```

### Writing Custom Exception Handlers
1. Subclass the appropriate handler base class
2. Register in the JSON config file
3. Ensure handler is referenced by `ExceptionHandlerManagerRISCV`

### Adding New RISC-V Extensions
1. Define instructions in XML
2. Create needed operand subclasses
3. Register in `TopLevelResourcesRISCV`
4. Add to `instruction_tree.py`
5. Update choice trees for operand selection
6. Add to config XML

### New DUT Targets
Add a target directory under `target/` with simulator config and run scripts. Reference `target/README.md` for the pattern.

## Key Files to Modify

| Extension | Files to touch |
|-----------|---------------|
| New instruction | `riscv/arch_data/instr/`, `instruction_tree.py`, `config/` |
| New register | `riscv/arch_data/reg/`, `config/` |
| New operand type | `riscv/inc/OperandRISCV.h`, `riscv/src/OperandRISCV.cc`, `TopLevelResourcesRISCV.cc` |
| New paging mode | `riscv/arch_data/paging/`, `VmFactoryRISCV`, `PteAttributeRISCV` |
| New exception handler | `py/riscv/exception_handlers/`, JSON config |
| New target | `target/`, `config/` |

## Related Notes

- [[../03-riscv-layer/14-arch-data-xml]]
- [[../10-builder-utilities/01-overview]]
- [[../04-python-api/02-sequence-class]]
- [[../05-exception-handlers/01-overview]]
