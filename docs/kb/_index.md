# FORCE-RISCV Knowledge Base

FORCE-RISCV is an Instruction Sequence Generator (ISG) for RISC-V processor design verification. It generates randomized but architecturally valid instruction sequences from Python test templates, outputting ELF binaries for RTL simulators.

## Learning Paths

### Path A: Newcomer (get productive fast)

| Step | Note |
|------|------|
| 1 | [[01-getting-started/01-overview]] — What is FORCE-RISCV |
| 2 | [[01-getting-started/03-project-layout]] — Where things live |
| 3 | [[01-getting-started/02-quick-start]] — Clone, build, run |
| 4 | [[01-getting-started/05-hello-world-template]] — Understand a template |
| 5 | [[01-getting-started/06-running-tests]] — Run tests and regression |
| 6 | [[04-python-api/01-architecture-overview]] — Python API structure |
| 7 | [[04-python-api/02-sequence-class]] — The Sequence API |
| 8 | [[04-python-api/08-instruction-tree]] — Instruction selection |
| 9 | [[12-debugging-troubleshooting/01-output-files-guide]] — Output files |

### Path B: Developer (full depth)

After Path A, read in this order:

| Group | Topic | Key Notes |
|-------|-------|------------|
| 1 | Engine Architecture | [[02-core-cpp-engine/01-architecture-overview\|01-arch]], [[02-core-cpp-engine/02-main-and-startup\|02-startup]], [[02-core-cpp-engine/03-scheduler\|03-scheduler]], [[02-core-cpp-engine/04-generator\|04-generator]], [[02-core-cpp-engine/05-gen-agent-hierarchy\|05-agents]] |
| 2 | Instruction Lifecycle | [[02-core-cpp-engine/11-instruction-lifecycle\|11-instruction]], [[02-core-cpp-engine/12-operand-system\|12-operand]], [[02-core-cpp-engine/13-choices-system\|13-choices]], [[02-core-cpp-engine/14-constraint-system\|14-constraint]], [[02-core-cpp-engine/15-register-system\|15-register]], [[02-core-cpp-engine/16-memory-system\|16-memory]] |
| 3 | RISC-V Layer | [[03-riscv-layer/01-GeneratorRISCV\|01-GeneratorRISCV]], [[03-riscv-layer/02-ArchInfoRISCV\|02-ArchInfo]], [[03-riscv-layer/07-paging-svXX\|07-paging]], [[03-riscv-layer/12-vector-extension\|12-vectors]] |
| 4 | Generation Agents | [[02-core-cpp-engine/06-gen-instruction-agent\|06-instruction-agent]] |
| 5 | VM + Output | [[02-core-cpp-engine/17-virtual-memory-system\|17-VM]], [[02-core-cpp-engine/21-pyinterface-and-pybind11\|21-pybind11]], [[02-core-cpp-engine/22-config-system\|22-config]], [[02-core-cpp-engine/27-test-io-and-output\|27-output]] |
| 6 | Python API | [[04-python-api/05-GenThreadRISCV\|05-GenThreadRISCV]], [[04-python-api/06-EnvRISCV\|06-EnvRISCV]], [[04-python-api/09-choices-modifier\|09-modifier]], [[04-python-api/11-memory-configs\|11-memory]] |
| 7 | Exception Handlers | [[05-exception-handlers/01-overview\|Overview]] |
| 8 | Handcar + FPIX | [[06-handcar-cosim/01-overview\|Handcar]], [[07-fpix/01-overview\|FPIX]] |
| 9 | Config + Test Infra | [[08-configuration/01-overview\|Config]], [[09-test-infrastructure/01-overview\|Test Infra]] |
| 10 | Extending | [[13-extending-force/01-overview\|How to extend]] |

## Full Table of Contents

### 01-getting-started
- [[01-getting-started/01-overview|01-overview]]
- [[01-getting-started/02-quick-start|02-quick-start]]
- [[01-getting-started/03-project-layout|03-project-layout]]
- [[01-getting-started/04-building|04-building]]
- [[01-getting-started/05-hello-world-template|05-hello-world-template]]
- [[01-getting-started/06-running-tests|06-running-tests]]

### 02-core-cpp-engine
- [[02-core-cpp-engine/01-architecture-overview|01-architecture-overview]]
- [[02-core-cpp-engine/02-main-and-startup|02-main-and-startup]]
- [[02-core-cpp-engine/03-scheduler|03-scheduler]]
- [[02-core-cpp-engine/04-generator|04-generator]]
- [[02-core-cpp-engine/05-gen-agent-hierarchy|05-gen-agent-hierarchy]]
- [[02-core-cpp-engine/06-gen-instruction-agent|06-gen-instruction-agent]]
- [[02-core-cpp-engine/11-instruction-lifecycle|11-instruction-lifecycle]]
- [[02-core-cpp-engine/12-operand-system|12-operand-system]]
- [[02-core-cpp-engine/13-choices-system|13-choices-system]]
- [[02-core-cpp-engine/14-constraint-system|14-constraint-system]]
- [[02-core-cpp-engine/15-register-system|15-register-system]]
- [[02-core-cpp-engine/16-memory-system|16-memory-system]]
- [[02-core-cpp-engine/17-virtual-memory-system|17-virtual-memory-system]]
- [[02-core-cpp-engine/21-pyinterface-and-pybind11|21-pyinterface-and-pybind11]]
- [[02-core-cpp-engine/22-config-system|22-config-system]]
- [[02-core-cpp-engine/27-test-io-and-output|27-test-io-and-output]]

### 03-riscv-layer
- [[03-riscv-layer/01-GeneratorRISCV|01-GeneratorRISCV]]
- [[03-riscv-layer/02-ArchInfoRISCV|02-ArchInfoRISCV]]
- [[03-riscv-layer/03-InstructionRISCV|03-InstructionRISCV]]
- [[03-riscv-layer/04-OperandRISCV|04-OperandRISCV]]
- [[03-riscv-layer/05-RegisterRISCV|05-RegisterRISCV]]
- [[03-riscv-layer/06-EnumsRISCV|06-EnumsRISCV]]
- [[03-riscv-layer/07-paging-svXX|07-paging-svXX]]
- [[03-riscv-layer/08-vm-factory-control-blocks|08-vm-factory]]
- [[03-riscv-layer/09-initial-setup|09-initial-setup]]
- [[03-riscv-layer/10-exception-generation|10-exception-generation]]
- [[03-riscv-layer/11-switch-privilege-solver|11-switch-privilege]]
- [[03-riscv-layer/12-vector-extension|12-vector-extension]]
- [[03-riscv-layer/13-top-level-resources|13-top-level-resources]]
- [[03-riscv-layer/14-arch-data-xml|14-arch-data-xml]]

### 04-python-api
- [[04-python-api/01-architecture-overview|01-architecture-overview]]
- [[04-python-api/02-sequence-class|02-sequence-class]]
- [[04-python-api/03-gen-thread|03-gen-thread]]
- [[04-python-api/04-env-class|04-env-class]]
- [[04-python-api/05-GenThreadRISCV|05-GenThreadRISCV]]
- [[04-python-api/06-EnvRISCV|06-EnvRISCV]]
- [[04-python-api/07-instruction-map|07-instruction-map]]
- [[04-python-api/08-instruction-tree|08-instruction-tree]]
- [[04-python-api/09-choices-modifier|09-choices-modifier]]
- [[04-python-api/10-state-transition-handler|10-state-transition]]
- [[04-python-api/11-memory-configs|11-memory-configs]]
- [[04-python-api/12-address-table|12-address-table]]
- [[04-python-api/16-csr-trees-and-vector-tree|16-csr-vector-trees]]

### 05-exception-handlers
- [[05-exception-handlers/01-overview|01-overview]]

### 06-handcar-cosim
- [[06-handcar-cosim/01-overview|01-overview]]

### 07-fpix
- [[07-fpix/01-overview|01-overview]]

### 08-configuration
- [[08-configuration/01-overview|01-overview]]

### 09-test-infrastructure
- [[09-test-infrastructure/01-overview|01-overview]]

### 10-builder-utilities
- [[10-builder-utilities/01-overview|01-overview]]

### 11-test-suites
- [[11-test-suites/01-overview|01-overview]]

### 12-debugging-troubleshooting
- [[12-debugging-troubleshooting/01-output-files-guide|01-output-files-guide]]

### 13-extending-force
- [[13-extending-force/01-overview|01-overview]]

## Key Concepts

| Concept | See |
|---------|-----|
| Instruction generation flow | [[02-core-cpp-engine/06-gen-instruction-agent]] |
| Weighted random selection | [[02-core-cpp-engine/13-choices-system]] |
| Test template structure | [[01-getting-started/05-hello-world-template]] |
| Python ↔ C++ bridge | [[02-core-cpp-engine/21-pyinterface-and-pybind11]] |
| RISC-V paging (Sv32/39/48) | [[03-riscv-layer/07-paging-svXX]] |
| Exception handling | [[05-exception-handlers/01-overview]] |
| ISS co-simulation | [[06-handcar-cosim/01-overview]] |
| Output: ELF + .S | [[02-core-cpp-engine/27-test-io-and-output]] |
| Regression system | [[09-test-infrastructure/01-overview]] |
