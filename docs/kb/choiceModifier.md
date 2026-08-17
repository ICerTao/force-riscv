# ChoicesModifier 可配置项完整参考

**Key files:** `py/base/ChoicesModifier.py`, `py/base/ModifierUtils.py`, `riscv/arch_data/general/operand_choices.xml`, `riscv/arch_data/general/general_choices.xml`, `riscv/arch_data/general/dependence_choices.xml`, `riscv/arch_data/paging/paging_choices_sv*.xml`, `riscv/arch_data/reg/register_field_choices_rv*.xml`


## 一、modifyOperandChoices — 操作数选择

**类型 ID:** 0 (`EChoicesType::OperandChoices`)
**XML 来源:** `riscv/arch_data/general/operand_choices.xml`
**作用范围:** 指令操作数的生成行为，包括寄存器选择、数据对齐、地址前导指令、分支类型等。

指令xml文件中对指令的操作数寄存器类型进行了定义，通过`modifyOperandChoices`即可修改对应类型的操作数寄存器的生成选择策略
### 1.1 寄存器选择类

#### "GPRs"
控制通用寄存器 (x0-x31) 的选择概率。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| x0 - x31 | 0-31 | 各 10 | 均匀选择 32 个 GPR |

**用法示例：** 偏好使用 x5 和 x10
```python
self.modifyOperandChoices("GPRs", {"x5": 100, "x10": 100})
```

#### "Nonzero GPRs"
控制非零通用寄存器 (x1-x31) 的选择概率。用于不允许使用 x0 的场景。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| x1 - x31 | 1-31 | 各 10 | 均匀选择（不含 x0） |

#### "GPRs not x0, x2"
排除 x0 和 x2 的 GPR 选择。用于需要保留 x0（零寄存器）和 x2（栈指针）的场景。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| x1, x3 - x31 | 1, 3-31 | 各 10 | 均匀选择（不含 x0, x2） |

#### "Prime GPRs"
控制压缩指令 (RV32C) 可用的 3-bit 编码 GPR 子集 (x8-x15) 的选择概率。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| x8 - x15 | 0-7 | 各 10 | 压缩指令可用的 8 个 GPR |

#### "32-bit SIMD/FP registers"
控制 32 位浮点寄存器 (S0-S31) 的选择概率。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| S0 - S31 | 0-31 | 各 10 | 均匀选择 32 个 FP 寄存器 |

#### "16-bit SIMD/FP registers"
控制 16 位半精度浮点寄存器 (H0-H31) 的选择概率。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| H0 - H31 | 0-31 | 各 10 | 均匀选择 |

#### "64-bit SIMD/FP registers"
控制 64 位双精度浮点寄存器 (D0-D31) 的选择概率。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| D0 - D31 | 0-31 | 各 10 | 均匀选择 |

#### "Prime 64-bit SIMD/FP registers"
控制压缩指令可用的 64 位 FP 寄存器子集 (D8-D15)。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| D8 - D15 | 0-7 | 各 10 | 压缩指令可用的 8 个 FP 寄存器 |

#### "128-bit SIMD/FP registers"
控制 128 位四精度浮点寄存器 (Q0-Q31) 的选择概率。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Q0 - Q31 | 0-31 | 各 10 | 均匀选择 |

#### "Vector registers"
控制向量寄存器 (v0-v31) 的选择概率。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| v0 - v31 | 0-31 | 各 10 | 均匀选择 32 个向量寄存器 |

#### "Nonzero vector registers"
控制非零向量寄存器 (v1-v31) 的选择概率。v0 通常用作向量掩码寄存器。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| v1 - v31 | 1-31 | 各 10 | 均匀选择（不含 v0） |

### 1.2 数据对齐与地址类

指令xml文件中通过`*alignment`字段对指令的数据/地址对齐，通过`modifyOperandChoices`即可修改数据/地址产生时的对齐策略

#### "Data alignment"
**控制 load/store 指令的数据对齐方式。** 这是最常用的配置之一。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Aligned | 0 | **100** | 按数据大小对齐（SW 要求 4 字节对齐，SD 要求 8 字节对齐） |
| Unaligned | 1 | 0 | 字节对齐（允许任意地址，alignment=1） |
| Whole data aligned | 2 | 0 | 按完整数据大小对齐（对于非 2 的幂大小，向上取整） |

**代码路径：** `OperandConstraint.cc:587-596` → `LoadStoreOperand::GetAddressingAlignment()` → `AddressSolver::Solve()`

**用法示例：** 强制所有 load/store 使用非对齐地址
```python
self.modifyOperandChoices("Data alignment", {"Aligned": 0, "Unaligned": 100})
```

#### "Ordered data alignment"
控制原子/有序访问（AMO 指令）的数据对齐方式。结构与 "Data alignment" 相同。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Aligned | 0 | **100** | 按数据大小对齐 |
| Unaligned | 1 | 0 | 字节对齐 |
| Whole data aligned | 2 | 0 | 完整数据对齐 |

**代码路径：** `OperandConstraint.cc:589-590` — 当 `AtomicOrderedAccess()` 为 true 时使用此树。

#### "PC alignment"
控制分支指令的 PC 对齐方式。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Aligned | 0 | **100** | PC 按指令大小对齐（RV32=4, RV64=4, C 扩展=2） |
| Unaligned | 1 | 0 | 允许非对齐 PC（可能触发 InstructionAddressMisaligned 异常） |

**代码路径：** `OperandConstraint.cc:559` — `RegisterBranchOperandConstraint::Setup()`

#### "SP alignment"
控制栈指针 (SP/x2) 的对齐方式。当 load/store 的基址寄存器是 SP 时生效。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Aligned | 0 | 0 | SP 地址按 SP 对齐值对齐 |
| Unaligned | 1 | **100** | SP 地址不需要特殊对齐 |

**代码路径：** `OperandConstraint.cc:600` — `LoadStoreOperandConstraint::Setup()`

**注意：** 默认权重与直觉相反——默认是 Unaligned（权重 100），Aligned 是 0。这是因为 RISC-V 的 SP 对齐要求通常由软件约定而非硬件强制。

#### "Use addressing preamble"
控制是否允许在 load/store 指令前生成前导指令（preamble）来设置基址寄存器。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| no | 0 | 0 | 不使用前导指令（NoPreamble 模式） |
| yes | 1 | **100** | 允许生成前导指令 |

**代码路径：** `OperandConstraint.cc:419` — `AddressingOperandConstraint::Setup()`

**用法示例：** 禁用前导指令（所有地址操作必须直接用已有寄存器寻址）
```python
self.modifyOperandChoices("Use addressing preamble", {"no": 100, "yes": 0})
```

**⚠️ 注意：** 当设为 "no" 且 `OnlyChoice()` 返回 true 时，`mNoPreamble=true`。如果 `GenerateNoPreamble` 失败，指令会被静默跳过。

### 1.3 分支类型类

#### "Branch type choice"
控制分支指令选择近分支还是远分支。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Near branch | 0 | **50** | 近分支（PC 相对偏移，范围较小） |
| Long branch | 1 | **50** | 长分支（可能需要额外指令加载目标地址） |

**代码路径：** `OperandConstraint.cc` 中分支操作数的 Setup

**用法示例：** 强制只生成近分支
```python
self.modifyOperandChoices("Branch type choice", {"Near branch": 100, "Long branch": 0})
```

#### "Ret choice"
控制返回指令（JALR x0, ra, 0）的行为。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Legal return | 0 | **10** | 合法返回（ra 寄存器包含有效返回地址） |
| Illegal return | 1 | 0 | 非法返回（可能触发异常） |

### 1.4 数据模式类

#### "Integer data pattern"
控制整数寄存器的数据模式。用于 Data 指令（如向量加载中的立即数）。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| All one | 0 | 10 | 全 1 模式 (0xFFFF...) |
| All zero | 1 | 10 | 全 0 模式 |
| LSB zero | 2 | 10 | 最低位为 0 |
| LSB one | 3 | 10 | 最低位为 1 |
| MSB zero | 4 | 10 | 最高位为 0 |
| MSB one | 5 | 10 | 最高位为 1 |
| Signed saturated | 6 | 10 | 有符号饱和值 |
| Unsigned saturated | 7 | 10 | 无符号饱和值 |
| Signed almost saturated | 8 | 10 | 接近有符号饱和 |
| Unsigned almost saturated | 9 | 10 | 接近无符号饱和 |
| Signed saturated plug one | 10 | 10 | 有符号饱和值 + 1 |
| Unsigned saturated plug one | 11 | 10 | 无符号饱和值 + 1 |
| Random | 12 | **1000** | 随机值（默认最常用） |

#### "Floating-point data pattern"
控制浮点寄存器的数据模式。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Non-zero | 0 | 10 | 非零值 |
| Positive-zero | 1 | 10 | 正零 (+0.0) |
| Negative-zero | 2 | 10 | 负零 (-0.0) |
| Positive-infinity | 3 | 10 | 正无穷 |
| Negative-infinity | 4 | 10 | 负无穷 |
| Quiet-nan | 5 | 10 | 安静 NaN |
| Signal-nan | 6 | 10 | 信号 NaN |
| Random | 7 | **1000** | 随机值（默认最常用） |

#### "FP-SIMD register data choices"
控制 FP/SIMD 寄存器使用整数模式还是浮点模式。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Integer data pattern | 0 | 10 | 使用整数数据模式 |
| Floating-point data pattern | 1 | **90** | 使用浮点数据模式（默认偏好） |

#### "Load data"
控制 load 指令的数据来源地址类型。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Load store address | 0 | **80** | 从 load/store 地址范围加载 |
| Branch address | 1 | 10 | 从分支地址范围加载 |
| Random | 2 | 10 | 随机地址范围 |

#### "Rounding mode"
控制浮点指令的舍入模式。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| RNE | 0 | 10 | 向最近偶数舍入 (Round to Nearest, ties to Even) |
| RTZ | 1 | 10 | 向零舍入 (Round Toward Zero) |
| RDN | 2 | 10 | 向下舍入 (Round Down) |
| RUP | 3 | 10 | 向上舍入 (Round Up) |
| RMM | 4 | 10 | 向最近舍入 (Round to Nearest, ties to Max Magnitude) |
| DYN | 7 | 10 | 动态舍入模式（由 frm CSR 指定） |

### 1.5 向量掩码类

#### "Vector mask"
控制向量指令的掩码行为。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Vector result | 0 | **10** | 使用向量掩码（v0 寄存器） |
| Unmasked | 1 | **10** | 不使用掩码（所有元素都执行） |

### 1.6 内存屏障类

#### "Fence mode"
控制 FENCE 指令的模式。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| none | 0 | **10** | 标准 FENCE（无 TSO 模式） |
| TSO | 8 | 0 | TSO（Total Store Ordering）模式 |

#### "Barrier option"
控制 FENCE 指令的前后继操作类型（pred/succ）。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| none | 0 | 10 | 无操作 |
| W | 1 | 10 | 写 (Write) |
| R | 2 | 10 | 读 (Read) |
| RW | 3 | 10 | 读写 |
| O | 4 | 10 | 输出 (Output) |
| OW | 5 | 10 | 输出+写 |
| OR | 6 | 10 | 输出+读 |
| ORW | 7 | 10 | 输出+读+写 |
| I | 8 | 10 | 输入 (Input) |
| IW | 9 | 10 | 输入+写 |
| IR | 10 | 10 | 输入+读 |
| IRW | 11 | 10 | 输入+读+写 |
| IO | 12 | 10 | 输入+输出 |
| IOW | 13 | 10 | 输入+输出+写 |
| IOR | 14 | 10 | 输入+输出+读 |
| IORW | 15 | 10 | 输入+输出+读+写 |

### 1.7 地址重用类

这四个选择树控制 load/store 指令间的地址重用行为，用于生成依赖关系。

#### "Read after read address reuse"
| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| No reuse | 0 | 0 | 读操作不重用之前的读地址 |
| Reuse | 1 | **100** | 读操作可以重用之前的读地址 |

#### "Read after write address reuse"
| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| No reuse | 0 | 0 | 读操作不重用之前的写地址 |
| Reuse | 1 | **100** | 读操作可以重用之前的写地址 |

#### "Write after read address reuse"
| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| No reuse | 0 | 0 | 写操作不重用之前的读地址 |
| Reuse | 1 | **100** | 写操作可以重用之前的读地址 |

#### "Write after write address reuse"
| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| No reuse | 0 | 0 | 写操作不重用之前的写地址 |
| Reuse | 1 | **100** | 写操作可以重用之前的写地址 |

**代码路径：** `OperandConstraint.cc:505-525` — `AddressReuseMode::Setup()`

**用法示例：** 禁用所有地址重用
```python
self.modifyOperandChoices("Read after read address reuse", {"No reuse": 100, "Reuse": 0})
self.modifyOperandChoices("Read after write address reuse", {"No reuse": 100, "Reuse": 0})
self.modifyOperandChoices("Write after read address reuse", {"No reuse": 100, "Reuse": 0})
self.modifyOperandChoices("Write after write address reuse", {"No reuse": 100, "Reuse": 0})
```

---

## 二、modifyRegisterFieldValueChoices — 寄存器字段值选择

**类型 ID:** 1 (`EChoicesType::RegisterFieldValueChoices`)
**XML 来源:** `riscv/arch_data/reg/register_field_choices_rv64.xml`（rv32 有对应文件）
**作用范围:** CSR 和系统寄存器的字段值初始化。

### 2.1 mstatus 相关

#### "mstatus.VS"
向量单元状态字段。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Vector unit off | 0 | 0 | 向量单元关闭 |
| Vector unit initial | 1 | **10** | 向量单元初始状态 |
| Vector unit clean | 2 | **10** | 向量单元干净状态 |
| Vector unit dirty | 3 | **10** | 向量单元脏状态 |

### 2.2 sstatus 相关

#### "sstatus.MXR"
Make eXecutable Readable 位。控制是否可读取可执行页面。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| No make executable readable | 0 | **10** | MXR=0，不可执行的页面不可读 |
| Make executable readable | 1 | 0 | MXR=1，可执行的页面也可读 |

#### "sstatus.SUM"
Supervisor User Memory access 位。控制 S 模式是否可访问 U 模式内存。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| No Supervisor access to User Memory | 0 | **10** | SUM=0，S 模式不可访问 U 模式页面 |
| Supervisor access to User Memory | 1 | 0 | SUM=1，S 模式可访问 U 模式页面 |

### 2.3 misa 扩展位

每个 `misa.X` 选择树控制一个 ISA 扩展是否启用。常用选项：

| 选择树 | 含义 | 默认 |
|--------|------|------|
| `misa.A` | Atomic 扩展 | 启用 (1) |
| `misa.C` | Compressed 扩展 | 启用 (1) |
| `misa.D` | Double-precision FP | 启用 (1) |
| `misa.F` | Single-precision FP | 启用 (1) |
| `misa.I` | Integer base ISA | 启用 (1) |
| `misa.M` | Multiply/Divide | 启用 (1) |
| `misa.S` | Supervisor mode | 启用 (1) |
| `misa.U` | User mode | 启用 (1) |
| `misa.V` | Vector 扩展 | 启用 (1) |
| `misa.H` | Hypervisor 扩展 | 禁用 (0) |

**用法示例：** 禁用压缩扩展
```python
self.modifyRegisterFieldValueChoices("misa.C", {"Compressed extension is not supported": 100})
```

### 2.4 medeleg 异常委托

每个 `medeleg.X` 选择树控制一个异常类型是否委托给 S 模式。

| 选择树 | 含义 | 默认 |
|--------|------|------|
| `medeleg.Instruction address misaligned` | 指令地址非对齐异常 | 不委托 (0) |
| `medeleg.Instruction access fault` | 指令访问故障 | 不委托 (0) |
| `medeleg.Illegal instruction` | 非法指令 | 不委托 (0) |
| `medeleg.Breakpoint` | 断点 | 不委托 (0) |
| `medeleg.Load address misaligned` | 加载地址非对齐 | 不委托 (0) |
| `medeleg.Load access fault` | 加载访问故障 | 不委托 (0) |
| `medeleg.Store/AMO address misaligned` | 存储地址非对齐 | 不委托 (0) |
| `medeleg.Store/AMO access fault` | 存储访问故障 | 不委托 (0) |
| `medeleg.Environment call from U-mode` | U 模式 ECALL | 不委托 (0) |
| `medeleg.Environment call from S-mode` | S 模式 ECALL | 不委托 (0) |
| `medeleg.Instruction page fault` | 指令页故障 | 不委托 (0) |
| `medeleg.Load page fault` | 加载页故障 | 不委托 (0) |
| `medeleg.Store/AMO page fault` | 存储页故障 | 不委托 (0) |

**用法示例：** 将所有异常委托给 S 模式
```python
for name in ["medeleg.Instruction address misaligned", "medeleg.Load address misaligned",
             "medeleg.Store/AMO address misaligned", "medeleg.Illegal instruction"]:
    self.modifyRegisterFieldValueChoices(name, {"Delegate to S-mode": 100})
```

### 2.5 向量 vtype 字段

#### "vtype.VLMUL"
向量寄存器组乘数 (Vector Length Multiplier)。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| 32 register groups | 0 | 10 | LMUL=1，32 个寄存器组 |
| 16 register groups | 1 | 10 | LMUL=2，16 个寄存器组 |
| 8 register groups | 2 | 10 | LMUL=4，8 个寄存器组 |
| 4 register groups | 3 | 10 | LMUL=8，4 个寄存器组 |
| Reserved | 4 | 0 | 保留 |
| 1/8, 32 register groups | 5 | 10 | LMUL=1/8 |
| 1/4, 32 register groups | 6 | 10 | LMUL=1/4 |
| 1/2, 32 register groups | 7 | 10 | LMUL=1/2 |

#### "vtype.VSEW"
向量标准元素宽度 (Vector Standard Element Width)。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| 8-bit elements | 0 | 0 | SEW=8 |
| 16-bit elements | 1 | **10** | SEW=16 |
| 32-bit elements | 2 | **10** | SEW=32 |
| 64-bit elements | 3 | **10** | SEW=64 |
| 128-bit elements | 4 | 0 | SEW=128 |
| 256-bit elements | 5 | 0 | SEW=256 |
| 512-bit elements | 6 | 0 | SEW=512 |
| 1028-bit elements | 7 | 0 | SEW=1028 |

#### "vtype.VTA"
向量尾部元素策略 (Vector Tail Agnostic)。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Tail elements remain undisturbed | 0 | **10** | 尾部元素保持不变 |
| Tail elements may be overwritten | 1 | **10** | 尾部元素可能被覆盖 |

#### "vtype.VMA"
向量掩码元素策略 (Vector Mask Agnostic)。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Inactive elements remain undisturbed | 0 | **10** | 非活跃元素保持不变 |
| Inactive elements may be overwritten | 1 | **10** | 非活跃元素可能被覆盖 |

---

## 三、modifyPagingChoices — 分页选择

**类型 ID:** 2 (`EChoicesType::PagingChoices`)
**XML 来源:** `riscv/arch_data/paging/paging_choices_sv39.xml`（sv32, sv48 有对应文件）
**作用范围:** 虚拟内存分页系统的各种行为。

**命名约定：** 分页选择树名称包含特权级和 stage 信息，格式为 `"名称#特权级#stage N"`。例如 `"Page size#4K granule#S#stage 1"` 表示 S 模式、stage 1、4K 粒度下的页大小选择。

### 3.1 通用分页选择

#### "Page Allocation Scheme"
页面分配策略。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| RandomFreeAlloc | 0 | **100** | 随机空闲分配（从可用页面中随机选择） |
| FlatMapAlloc | 1 | 0 | 平坦映射分配（虚拟地址 = 物理地址） |

#### "Data Page Aliasing"
数据页面是否使用别名（多个虚拟页映射到同一物理页）。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| NoAliasing | 0 | **10** | 不使用别名 |
| Aliasing | 1 | 0 | 使用别名 |

#### "Instruction Page Aliasing"
指令页面是否使用别名。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| NoAliasing | 0 | **10** | 不使用别名 |
| Aliasing | 1 | 0 | 使用别名 |

#### "Root Page Table Aliasing"
根页表是否使用别名。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| NoAlias | 0 | **10** | 不尝试别名 |
| Alias | 1 | 0 | 尝试别名 |

### 3.2 页大小选择

#### "Page size#4K granule#S#stage 1"
控制 S 模式 stage 1 的页大小分配。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| 4K | 0 | **97** | 4KB 页面（最低级别页表） |
| 2M | 1 | 2 | 2MB 超级页（一级页表） |
| 1G | 2 | 1 | 1GB 超级页（二级页表） |

#### "System Page size#4K granule#S#stage 1"
系统页面（如页表自身所在的页面）的大小选择。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| 4K | 0 | **100** | 4KB（系统页面总是 4K） |
| 2M | 1 | 0 | 2MB |
| 1G | 2 | 0 | 1GB |

### 3.3 PTE 属性生成选择

这些选择树控制页表项 (PTE) 的各个属性位。

#### "V#S#stage 1"（Valid 位）
| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| V=0 | 0 | 1 | 无效页表项 |
| V=1 | 1 | **100** | 有效页表项 |

#### "DA#S#stage 1"（Dirty/Accessed 位）
| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| DA=0b00 | 0 | 1 | 未访问、未脏 |
| DA=0b01 | 1 | **100** | 已访问、未脏 |
| DA=0b10 | 2 | 1 | 未访问、已脏 |
| DA=0b11 | 3 | **100** | 已访问、已脏 |

#### "G#S#stage 1"（Global 位）
| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| G=0 | 0 | **100** | 非全局页面 |
| G=1 | 1 | 0 | 全局页面 |

#### "U#S#stage 1"（User 位）
| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| U=0 | 0 | **10** | S 模式页面 |
| U=1 | 1 | **10** | U 模式页面 |

#### "X#S#stage 1"（eXecute 位）
| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| X=0 | 0 | **10** | 不可执行 |
| X=1 | 1 | **10** | 可执行 |

#### "WR#S#stage 1"（Write/Read 位）
| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| no access | 0 | 10 | 无访问权限 |
| read access | 1 | **100** | 只读 |
| invalid WR | 2 | 1 | 无效组合（XOR reserved） |
| readwrite access | 3 | **100** | 可读写 |

### 3.4 异常控制选择

#### "InstructionPageFault#S#stage 1" 等
控制各类页故障的生成行为。每种异常类型有相同结构：

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Prevent | 0 | **100** | 预防（确保不触发此异常） |
| Allow | 1 | 0 | 允许（不主动预防，可能自然触发） |
| Trigger | 2 | 0 | 触发（主动构造条件触发此异常） |

**可用的异常类型：**
- `InstructionPageFault#S#stage 1` — 指令页故障
- `LoadPageFault#S#stage 1` — 加载页故障
- `StoreAmoPageFault#S#stage 1` — 存储/AMO 页故障
- `InstructionAccessFault#S#stage 1` — 指令访问故障
- `LoadAccessFault#S#stage 1` — 加载访问故障
- `StoreAmoAccessFault#S#stage 1` — 存储/AMO 访问故障

**用法示例：** 主动触发存储页故障
```python
self.modifyPagingChoices("StoreAmoPageFault#S#stage 1", {"Trigger": 100})
```

### 3.5 页故障注入选择

这些选择树控制在页表构建时注入特定错误以触发页故障。

#### "Invalid V#level N#S#stage 1"
在指定级别注入无效 V 位。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| false | 0 | **100** | V=1，有效 |
| true | 1 | 0 | V=0，无效（触发 Page Fault） |

可用级别：level 0, level 1, level 2

#### "Invalid DA#level N#S#stage 1"
在指定级别注入无效 Dirty/Accessed 位。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| false | 0 | **100** | DA 有效 |
| true | 1 | 0 | DA 无效（触发 Page Fault） |

#### "Invalid X#level N#S#stage 1"
在指定级别注入无效 eXecute 位。

#### "Invalid WR#level N#S#stage 1"
在指定级别注入无效 Write/Read 位。

#### "Invalid U#level N#S#stage 1"
在指定级别注入无效 User 位。

#### "Misaligned Superpage#level N#S#stage 1"
在指定级别注入未对齐的超级页地址。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| false | 0 | **100** | 地址有效 |
| true | 1 | 0 | 地址无效（触发 Page Fault） |

#### "Last Level Pointer#level 0#S#stage 1"
控制最后一级页表项是叶节点还是指针。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| false | 0 | **100** | 叶节点（正常） |
| true | 1 | 0 | 指针（触发 Page Fault） |

#### "Va Address Error#S#stage 1"
注入虚拟地址错误。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| false | 0 | **100** | 地址有效 |
| true | 1 | 0 | 地址无效 |

---

## 四、modifyGeneralChoices — 通用选择

**类型 ID:** 3 (`EChoicesType::GeneralChoices`)
**XML 来源:** `riscv/arch_data/general/general_choices.xml`
**作用范围:** 测试流程控制、特权态切换、异常重定向等通用行为。

### 4.1 测试流程控制

#### "Starting jump"
控制测试开始时的跳转方式。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Branch | 0 | 0 | 使用 Branch 指令跳转 |
| RET | 1 | **10** | 使用 RET 指令跳转（通过设置 ra 寄存器） |

#### "Ending test"
控制测试结束方式。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Tube | 0 | 0 | 使用 Tube（外部终止信号） |
| BranchSelf | 1 | **10** | 使用自循环分支（`j .`） |

#### "Reloading register methods"
控制寄存器重载的方式。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Move | 0 | **40** | 使用 move 指令（LUI+ADDI 等） |
| Load | 1 | **60** | 使用 load 指令从内存加载 |

#### "Reloading register alignment"
控制寄存器重载时的内存对齐。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Quadruple word | 0x10 | **70** | 16 字节对齐 |
| Double word | 0x8 | 10 | 8 字节对齐 |
| Word | 0x4 | 10 | 4 字节对齐 |
| Byte | 0x1 | 10 | 字节对齐 |

#### "Resolving free page range methods"
控制空闲页面范围的解析方式。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| low range | 0 | **40** | 从低地址范围解析 |
| high range | 1 | **40** | 从高地址范围解析 |
| cross range | 2 | 20 | 跨范围从高到低解析 |

### 4.2 特权态切换选择

#### "Privilege Switch - Target Privilege"
控制特权态切换的目标特权级。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| U | 0 | **10** | 切换到 U 模式 |
| S | 1 | **10** | 切换到 S 模式 |
| H | 2 | 0 | 切换到 H 模式（默认禁用） |
| M | 3 | **10** | 切换到 M 模式 |

#### "Privilege level switch to lower or same level"
控制向低特权级或同级切换的方式。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| ECALL | 1 | **10** | 使用 ECALL 指令 |
| xRET | 2 | **10** | 使用 xRET 指令（MRET/SRET/URET） |

#### "Privilege Switch - Default Target State"
控制特权切换后的默认目标状态。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Same | 2 | **10** | 保持当前状态 |
| Random | 4 | **10** | 随机选择状态 |

#### "Privilege Switch - Interrupt Mask"
控制特权切换后的中断掩码。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| 0 | 0 | **10** | xIE=0（中断禁用） |
| 1 | 1 | **10** | xIE=1（中断启用） |

#### "Privilege Switch - SUM Bit"
控制特权切换后的 SUM 位。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| 0 | 0 | **10** | SUM=0 |
| 1 | 1 | **10** | SUM=1 |

#### "Privilege Switch - MXR Bit"
控制特权切换后的 MXR 位。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| 0 | 0 | **10** | MXR=0 |
| 1 | 1 | **10** | MXR=1 |

#### "Privilege Switch - MPRV Bit"
控制特权切换后的 MPRV 位（Modify PRiVilege）。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| 0 | 0 | **10** | MPRV=0（load/store 使用当前特权级） |
| 1 | 1 | **10** | MPRV=1（load/store 使用 MPP 指定的特权级） |

### 4.3 异常重定向选择

每个 "Redirect Trap - X" 选择树控制对应异常类型是否重定向到 S 模式处理。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| DoNotRedirect | 0 | **10** | 不重定向（在当前模式处理） |
| DoRedirect | 1 | 0 | 重定向到 S 模式 |

**可用的异常重定向类型：**
- `Redirect Trap - Instruction address misaligned`
- `Redirect Trap - Instruction access fault`
- `Redirect Trap - Illegal instruction`
- `Redirect Trap - Breakpoint`
- `Redirect Trap - Load address misaligned`
- `Redirect Trap - Load access fault`
- `Redirect Trap - Store/AMO address misaligned`
- `Redirect Trap - Store/AMO access fault`
- `Redirect Trap - Environment call from U-mode`
- `Redirect Trap - Environment call from S-mode`
- `Redirect Trap - Instruction page fault`
- `Redirect Trap - Load page fault`
- `Redirect Trap - Store/AMO page fault`

### 4.4 向量相关

#### "Skip Generation - Vector AMO"
控制当 SEW < 32 时是否跳过向量 AMO 指令生成。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| DoNotSkip | 0 | 0 | 不跳过 |
| DoSkip | 1 | **10** | 跳过（SEW < 32 时 AMO 无意义） |

#### "Reset vstart"
控制异常后是否重置 vstart CSR。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| NoReset | 0 | 0 | 不重置 |
| Reset | 1 | **10** | 重置 vstart 为 0 |

---

## 五、modifyDependenceChoices — 依赖关系选择

**类型 ID:** 4 (`EChoicesType::DependenceChoices`)
**XML 来源:** `riscv/arch_data/general/dependence_choices.xml`
**作用范围:** 指令间数据依赖关系的生成策略。

### 5.1 源操作数依赖

#### "Source Dependency"
控制新指令的源寄存器是否依赖于之前指令。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Source after source | 0 | **10** | 源寄存器依赖于之前指令的源寄存器 |
| Source after target | 1 | **10** | 源寄存器依赖于之前指令的目标寄存器 |
| No source dependence | 2 | **10** | 无依赖 |

### 5.2 目标操作数依赖

#### "Target Dependency"
控制新指令的目标寄存器是否依赖于之前指令。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| Target after source | 0 | **10** | 目标寄存器覆盖之前指令的源寄存器 |
| Target after target | 1 | **10** | 目标寄存器覆盖之前指令的目标寄存器 |
| No target dependence | 2 | **10** | 无依赖 |

### 5.3 依赖优先级

#### "Inter-Dependency Priority"
控制依赖关系的优先级策略。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| The nearest | 0 | 1 | 依赖最近的指令 |
| The farthest | 1 | 1 | 依赖最远的指令 |
| Optimal | 2 | **50** | 最优依赖（覆盖最多指令窗口） |
| Random | 3 | **50** | 随机选择 |

#### "The Optimal Inter-Dependency Direction"
当选择 "Optimal" 优先级时，控制依赖方向。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| From the nearest to the farthest | 0 | **50** | 从近到远 |
| From the farthest to the nearest | 1 | **50** | 从远到近 |

### 5.4 寄存器依赖模式

#### "Register Dependency"
控制整体寄存器依赖模式。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| No dependency | 0 | **10** | 无依赖 |
| Inter-dependency | 1 | **10** | 指令间依赖 |
| Intra-dependency | 2 | 0 | 指令内依赖 |

### 5.5 投机依赖恢复

#### "Recover Speculative Dependency"
控制是否恢复投机依赖。

| 选项 | 值 | 默认权重 | 含义 |
|------|-----|---------|------|
| No | 0 | 0 | 不恢复 |
| Yes | 1 | **10** | 恢复投机依赖 |

---

## 六、系统寄存器选择（RegisterOperand 类型）

**XML 来源:** `riscv/arch_data/reg/system_register_choices_rv64.xml`
**修改方法：** `modifyRegisterFieldValueChoices`（虽然类型是 RegisterOperand，但通过 RegisterFieldValue 修改器访问）

#### "System registers"
控制系统寄存器的选择概率。所有系统寄存器默认权重为 0（不会被随机选中），只有 `mscratch` 默认权重为 10。

**用法示例：** 偏好访问 mstatus 和 sstatus
```python
self.modifyRegisterFieldValueChoices("System registers", {"mstatus": 100, "sstatus": 100})
```

---

## 七、内置 Modifier 与便捷修改方法

FORCE-RISCV 提供了多个层次的便捷方法来修改 choices 配置，从预定义的 Modifier 类到 GenThread/Sequence 的快捷 API。

### 7.1 预定义 Modifier 类（直接可用）

#### `py/base/ModifierUtils.py` — 通用 Modifier

| 类名 | 修改内容 | 源码位置 |
|------|---------|---------|
| `AddressReuseEnabledChoicesModifier` | 启用所有地址重用（RAW/WAR/WAW/RAWR） | ModifierUtils.py:19 |
| `AlignedDataOnlyChoicesModifier` | 强制所有 load/store 数据对齐 | ModifierUtils.py:29 |
| `UnalignedDataOnlyChoicesModifier` | 强制所有 load/store 数据非对齐（alignment=1） | ModifierUtils.py:40 |
| `DataProcessingAddressResultChoicesModifier` | 数据处理结果使用 load/store 地址 | ModifierUtils.py:51 |
| `NearBranchOnlyChoicesModifier` | 强制只生成近分支 | ModifierUtils.py:58 |
| `NoSpXzrChoicesModifier` | 排除 SP(x2) 和 XZR 的使用 | ModifierUtils.py:67 |

**使用示例：**
```python
from base.ModifierUtils import UnalignedDataOnlyChoicesModifier

class MainSequence(Sequence):
    def generate(self, **kargs):
        # 一键应用：所有 load/store 变为非对齐
        mod = UnalignedDataOnlyChoicesModifier(self.genThread)
        mod.apply()
        # ... 生成指令 ...
        mod.revert()  # 可选：恢复原始配置
```

#### `py/riscv/ModifierUtils.py` — RISC-V 专用 Modifier

##### `PageFaultModifier` — 页故障注入（最复杂的内置 Modifier）

**源码位置：** `py/riscv/ModifierUtils.py:25`

这是一个功能丰富的 Modifier，支持按类型、级别、特权级精细控制页故障注入。

**支持的故障类型：**
- `Invalid DA` — Dirty/Accessed 位无效
- `Invalid U` — User 位无效
- `Invalid X` — eXecute 位无效
- `Invalid WR` — Write/Read 位无效
- `Invalid V` — Valid 位无效

**使用方式：**

```python
from riscv.ModifierUtils import PageFaultModifier

class MainSequence(Sequence):
    def generate(self, **kargs):
        pf_mod = PageFaultModifier(self.genThread, self.getGlobalState("AppRegisterWidth"))

        # 方式 1：注入所有类型的页故障
        pf_mod.apply(All=True)

        # 方式 2：注入特定类型的页故障
        pf_mod.apply(Type="Invalid V", Level=[0, 1], Weight=50)

        # 方式 3：手动分步调用
        pf_mod.update(Type="Invalid DA", Level=[0], Weight=100)
        pf_mod.commitSet()
```

**参数说明：**

| 参数 | 类型 | 含义 |
|------|------|------|
| `All` | bool | 为 True 时注入所有支持的故障类型 |
| `Type` | str | 故障类型名称（如 `"Invalid V"`） |
| `Level` | list[int] | 页表级别列表（Sv39: 0-2, Sv48: 0-3） |
| `Privilege` | list[str] | 特权级列表（默认 `["S"]`） |
| `Weight` | int | 注入概率权重 0-100（默认 100） |

**内部会自动处理：**
- 根据当前分页模式（Sv32/39/48）确定可用的页表级别
- 调用 `modifyExceptionRegulation()` 确保异常不会被 Prevent
- 对 `Misaligned Superpage` 和 `Last Level Pointer` 自动调整页大小权重

##### `TrapsRedirectModifier` — 异常委托/重定向

**源码位置：** `py/riscv/ModifierUtils.py:146`

便捷地控制异常的委托（delegate 到 S 模式）和重定向（redirect 到 S 模式）。

**使用方式：**

```python
from riscv.ModifierUtils import TrapsRedirectModifier

class MainSequence(Sequence):
    def generate(self, **kargs):
        trap_mod = TrapsRedirectModifier(self.genThread)

        # 委托异常到 S 模式（修改 medeleg CSR）
        trap_mod.update(ExceptionCode="Store/AMO address misaligned", TrapChoice="Delegate")
        trap_mod.update(ExceptionCode="Load address misaligned", TrapChoice="Delegate", Weight=50)

        # 重定向异常到 S 模式（修改 Redirect Trap 选择树）
        trap_mod.update(ExceptionCode="Breakpoint", TrapChoice="Redirect")

        trap_mod.commit()
```

**参数说明：**

| 参数 | 类型 | 含义 |
|------|------|------|
| `ExceptionCode` | str | 异常名称（如 `"Store/AMO address misaligned"`） |
| `TrapChoice` | str | `"Delegate"`（委托 medeleg）或 `"Redirect"`（重定向） |
| `Weight` | int | 权重 0-100（默认 100） |

**支持的异常代码：**
- `Instruction address misaligned` / `Instruction access fault`
- `Illegal instruction` / `Breakpoint`
- `Load address misaligned` / `Load access fault`
- `Store/AMO address misaligned` / `Store/AMO access fault`
- `Environment call from U-mode` / `Environment call from S-mode`
- `Instruction page fault` / `Load page fault` / `Store/AMO page fault`

### 7.2 GenThread 快捷 API

GenThread 提供了两个直接方法来应用 Modifier，无需手动创建实例：

#### `applyChoiceModifier(mod_class)`

**源码位置：** `py/base/GenThread.py:634`

一行代码应用 Modifier（创建实例 → apply → 自动 commit）：

```python
# 在 GenThread 子类或 Sequence 中
self.genThread.applyChoiceModifier(UnalignedDataOnlyChoicesModifier)
```

等价于：
```python
mod = UnalignedDataOnlyChoicesModifier(self.genThread)
mod.apply()
```

#### `addSetupModifier(mod_class)`

**源码位置：** `py/base/GenThread.py:263`

将 Modifier 注册到 `setupModifiers` 列表，在 GenThread setup 阶段自动 apply：

```python
class MyGenThread(GenThreadRISCV):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # 在 setup 阶段自动应用
        self.addSetupModifier(AlignedDataOnlyChoicesModifier)
        self.addSetupModifier(NearBranchOnlyChoicesModifier)
```

**执行时机：** `GenThread.setup()` → `initializeThread()` → 遍历 `setupModifiers` 调用 `apply()` → `genThreadInitFunc` → `setupSequences`

### 7.3 Sequence 辅助方法

Sequence 类提供了一些与 choices 相关的辅助方法：

#### `pickWeighted(weighted_dict)`

**源码位置：** `py/base/Sequence.py:331`

根据加权字典随机选择一个项（不修改全局选择树，仅用于单次选择）：

```python
# 按权重随机选择指令
instr = self.pickWeighted({"ADD##RISCV": 50, "SUB##RISCV": 30, "AND##RISCV": 20})
self.genInstruction(instr)

# 按权重随机选择寄存器
reg = self.pickWeighted({"x5": 100, "x10": 50, "x15": 25})
```

#### `choice(items)`

**源码位置：** `py/base/Sequence.py:208`

从序列中均匀随机选择一个元素：

```python
instr = self.choice(("ADD##RISCV", "SUB##RISCV", "AND##RISCV"))
self.genInstruction(instr)
```

#### `getRandomGPR(exclude="")` / `getRandomGPRs(number, exclude="")`

**源码位置：** `py/base/Sequence.py:257`

随机获取 GPR 索引（使用当前 GPR 选择树的权重）：

```python
reg = self.getRandomGPR(exclude="0,2")  # 排除 x0 和 x2
regs = self.getRandomGPRs(3, exclude="0")  # 获取 3 个不同的 GPR
```

### 7.4 genInstruction 参数级修改（单指令生效）

对于单条指令的配置修改，可以直接在 `genInstruction` 的参数字典中指定，无需 ChoicesModifier：

#### 布尔属性（`EInstrBoolAttrType`）

| 参数名 | 类型 | 含义 |
|--------|------|------|
| `"NoPreamble"` | int | 1=禁止生成前导指令 |
| `"NoRestriction"` | int | 1=跳过所有地址/对齐验证 |
| `"AlignedData"` | int | 1=强制数据对齐 |
| `"NoDataAbort"` | int | 1=禁止触发 Data Abort |
| `"UnalignedPC"` | int | 1=允许非对齐 PC |

```python
self.genInstruction("SW##RISCV", {"NoPreamble": 1, "LSTarget": 0x80000001})
self.genInstruction("SW##RISCV", {"NoRestriction": 1, "rs1": 5, "simm12": 1})
```

#### 约束属性（`EInstrConstraintAttrType`）

| 参数名 | 类型 | 含义 |
|--------|------|------|
| `"LSTarget"` | int | 指定 load/store 目标地址（触发 TargetConstraintForced） |
| `"BRTarget"` | int | 指定分支目标地址 |

```python
self.genInstruction("SW##RISCV", {"LSTarget": 0x80000001})
self.genInstruction("BEQ##RISCV", {"BRTarget": 0x80001000})
```

#### 操作数约束

| 参数名 | 类型 | 含义 |
|--------|------|------|
| `"rd"` / `"rs1"` / `"rs2"` | int/str | 指定寄存器索引或名称 |
| `"simm12"` / `"simm20"` | int | 指定立即数 |
| `"base"` / `"offset"` | — | LSTarget 的 base/offset 子操作数 |

```python
self.genInstruction("ADD##RISCV", {"rd": 5, "rs1": 10, "rs2": 15})
self.genInstruction("ADDI##RISCV", {"rd": "x5", "rs1": "x10", "simm12": 42})
```

### 7.5 其他修改机制

#### `Env.configureChoicesModifier(module_name)` — 外部模块加载

**源码位置：** `py/base/Env.py:87`

允许从外部 Python 模块动态加载 choices 配置：

```python
# 在 Env 或 Sequence 中调用
self.configureChoicesModifier("my_choices_config")
```

这会执行 `import my_choices_config` 并调用其 `configure_choices(gen_thread)` 函数。适用于将配置集中管理在独立文件中。

#### `gen_thread_initialization` 回调模式

多个测试模板使用模块级函数 `gen_thread_initialization(gen_thread)` 来注册修改，该函数在 GenThread setup 阶段被调用（在 `setupModifiers` 之后、`setupSequences` 之前）：

```python
# 模块级函数
def gen_thread_initialization(gen_thread):
    mod = ChoicesModifier(gen_thread)
    mod.modifyGeneralChoices("Privilege Switch - Target Privilege", {"M": 100})
    mod.commitSet()

# 模块级变量（GenThread 自动识别）
GenThreadInitialization = gen_thread_initialization
```

**使用此模式的测试文件：**
- `tests/riscv/exception_handlers/ecall_ebreak_force.py`
- `tests/riscv/exception_handlers/instruction_misaligned_exception_force.py`
- `tests/riscv/APIs/SetMisaInitialValue_force.py`
- `tests/riscv/paging/page_fault_on_load_store_force.py` 等

#### `registerSet()` / `register()` — 跨特权级持久化

普通 `commitSet()` 的修改在特权级切换后可能被上下文切换影响。`registerSet()` 将修改注册为持久化修改，跨特权级切换保持生效：

```python
choices_mod = ChoicesModifier(self.genThread)
choices_mod.modifyPagingChoices(
    "Page Allocation Scheme",
    {"RandomFreeAlloc": 0, "FlatMapAlloc": 10},
)
mod_id = choices_mod.registerSet()  # 而非 commitSet()
```

**典型场景：** 需要在 M 模式设置的配置，在切换到 S/U 模式后仍然生效。

#### `modifyVariable(name, value, "Choice")` — 变量级配置

**源码位置：** `py/base/Sequence.py:448`

修改生成器变量（非选择树），用于控制窗口大小等参数：

```python
self.modifyVariable("Inter-Dependency Window", "1-30:10", "Choice")
```

### 7.6 ChoicesModifier 基类 API 参考

所有自定义 Modifier 继承 `ChoicesModifier`（`py/base/ChoicesModifier.py`），可用方法：

| 方法 | 参数 | 返回值 | 含义 |
|------|------|--------|------|
| `modifyOperandChoices` | tree_name, mod_dict | — | 修改操作数选择树权重 |
| `modifyRegisterFieldValueChoices` | tree_name, mod_dict | — | 修改寄存器字段值选择树 |
| `modifyPagingChoices` | tree_name, mod_dict | — | 修改分页选择树 |
| `modifyGeneralChoices` | tree_name, mod_dict | — | 修改通用选择树 |
| `modifyDependenceChoices` | tree_name, mod_dict | — | 修改依赖关系选择树 |
| `commitSet` | — | commitId | 提交所有待提交的修改 |
| `registerSet` | — | registerId | 注册修改集（持久化，不可 revert） |
| `apply` | **kwargs | commitId | 调用 update() + commitSet() |
| `register` | **kwargs | registerId | 调用 update() + registerSet() |
| `revert` | commitId=None | — | 恢复到指定 commit 点 |
| `getChoicesTreeInfo` | tree_name, tree_type | dict | 查询选择树当前状态 |
| `update` | **kwargs | — | 子类必须重写的方法 |

### 7.7 自定义 Modifier 模板

```python
from base.ChoicesModifier import ChoicesModifier

class MyCustomModifier(ChoicesModifier):
    def __init__(self, gen_thread):
        super().__init__(gen_thread, "MyCustomModifier")

    def update(self, **kwargs):
        # 根据参数动态调整
        if kwargs.get("unaligned"):
            self.modifyOperandChoices("Data alignment", {"Unaligned": 100})
        if kwargs.get("no_preamble"):
            self.modifyOperandChoices("Use addressing preamble", {"no": 100})
        if kwargs.get("near_branch"):
            self.modifyOperandChoices("Branch type choice", {"Near branch": 100})

# 使用
mod = MyCustomModifier(self.genThread)
mod.apply(unaligned=True, no_preamble=True)
```

---

## 八、使用建议

### 8.1 生命周期管理

```python
class MyModifier(ChoicesModifier):
    def update(self, **kwargs):
        # 修改 1
        self.modifyOperandChoices("Data alignment", {"Aligned": 0, "Unaligned": 100})
        # 修改 2
        self.modifyPagingChoices("StoreAmoPageFault#S#stage 1", {"Trigger": 100})
        # 提交所有修改
        self.commitSet()

# 应用
mod = MyModifier(gen_thread)
mod.apply()

# ... 生成指令 ...

# 恢复原始权重
mod.revert(cid)  # cid 是 commitSet() 的返回值
```

### 8.2 作用域控制

- **全局生效：** 在 `GenThread.__init__()` 中通过 `self.setupModifiers` 注册
- **局部生效：** 在 `Sequence.generate()` 中创建、apply、然后 revert
- **单指令生效：** 使用 `genInstruction()` 的参数（如 `"LSTarget"`, `"NoPreamble"`）而非 ChoicesModifier

### 8.3 常见场景速查

| 需求 | 最简方式 | 底层修改树 |
|------|---------|-----------|
| 生成非对齐 load/store | `UnalignedDataOnlyChoicesModifier` | `"Data alignment"` → `{"Unaligned": 100}` |
| 禁用地址前导指令 | `modifyOperandChoices("Use addressing preamble", {"no": 100})` | `"Use addressing preamble"` |
| 注入页故障 | `PageFaultModifier.apply(Type="Invalid V")` | `"Invalid V#level N#S#stage 1"` |
| 委托异常到 S 模式 | `TrapsRedirectModifier.update(TrapChoice="Delegate", ...)` | `"medeleg.X"` |
| 强制近分支 | `NearBranchOnlyChoicesModifier` | `"Branch type choice"` → `{"Near branch": 100}` |
| 禁用地址重用 | `AddressReuseEnabledChoicesModifier`（反向：设 No reuse=100） | 四个 `"*address reuse"` |
| 偏好使用 x5-x10 | `modifyOperandChoices("GPRs", {"x5": 100, "x10": 100})` | `"GPRs"` + `"Nonzero GPRs"` |
| 启用向量扩展 | `modifyRegisterFieldValueChoices("misa.V", {...})` | `"misa.V"` |
| 控制向量元素宽度 | `modifyRegisterFieldValueChoices("vtype.VSEW", {...})` | `"vtype.VSEW"` |
| 控制 FP 舍入模式 | `modifyOperandChoices("Rounding mode", {"RNE": 100})` | `"Rounding mode"` |
| 单条指令非对齐 | `genInstruction("SW##RISCV", {"LSTarget": addr, "NoPreamble": 1})` | 无需 Modifier |
| 单条指令跳过验证 | `genInstruction("SW##RISCV", {"NoRestriction": 1})` | 无需 Modifier |

