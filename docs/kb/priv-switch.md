
## 特权态ENUM

FORCE-RISCV 支持 RISC-V 标准的三种特权模式：

| 模式      | 编码  |
| ------- | --- |
| U-mode  | 0   |
| S-mode  | 1   |
| M-mode  | 3   |
| VS-mode | 5   |
| VU-mode | 4   |

- C++ 枚举：`riscv/inc/EnumsRISCV.h` — `EPrivilegeLevelType`
- Python 枚举：`py/riscv/PrivilegeLevel.py` — `PrivilegeLevelRISCV`

VM 翻译体制映射（`riscv/src/VmInfoRISCV.cc`）：

- M-mode → `EVmRegimeType::M`（使用 M 态页表）
- S-mode / U-mode → `EVmRegimeType::S`（共享 S 态页表翻译体制）
- VS-mode/VU-mode → `EVmRegimeType::VS`（共享 VS 态页表翻译体制）

## systemCall API 

 `self.systemCall()` 底层走 `SystemCallSequence.generate()`。

### 参数详解

```python
self.systemCall({
    "Function": "SwitchPrivilegeLevel",   # 可选，默认即为此值
    "PrivilegeLevel": 3,                  # 目标特权级
    "TargetAddr": 0x80001000,             # 切态后恢复执行的地址
    "SkipAddrValidation": 0,              # 是否跳过地址校验
    "AddrChoicesModID": choices_mod_id,   # 地址生成的 choices 修改集 ID
    "InterruptMask": "Random",            # xIE 字段的目标值
})
```

#### `Function`（可选）

- 含义：系统调用的功能名称
- 可选值：`"SwitchPrivilegeLevel"`（目前唯一支持的值）
- 默认值：`"SwitchPrivilegeLevel"`
- 代码位置：`py/riscv/SystemCallSequence.py:40`

#### `PrivilegeLevel`（可选）

- 含义：目标特权级
- 可选值：
    - `"U"` / `0` — User 模式
    - `"S"` / `1` — Supervisor 模式
    - `"M"` / `3` — Machine 模式
    - `"VS"` / `5` — Virtual Supervisor 模式
    - `"VU"` / `4` — Virtual User 模式
    - `"Random"` — 随机选择目标特权级（通过 choices 树 `"Privilege Switch - Target Privilege"` 随机选取）
- 默认值：`"Random"`
- 解析逻辑：先尝试枚举名解析，再尝试整数解析（`SwitchPrivilegeSolverRISCV.cc:85-99`）

#### `TargetAddr`（可选）

- 含义：切态完成后恢复执行的指令地址（PC）
- 可选值：任意 64 位整数
- 默认值：随机生成一个有效的指令地址
- 行为：如果指定了地址但校验失败（不在有效虚拟地址范围内），会自动重新生成一个随机地址
- 代码位置：`SwitchPrivilegeSolverRISCV.cc:106-108`

#### `SkipAddrValidation`（可选）

- 含义：是否跳过对 `TargetAddr` 的有效性校验
- 可选值：`0`（校验）或 `1`（跳过校验）
- 默认值：`0`
- 注意：如果设为 `1` 但未指定 `TargetAddr`，会报错（无法在没有目标地址的情况下跳过校验）
- 代码位置：`SwitchPrivilegeSolverRISCV.cc:110-111`

#### `AddrChoicesModID`（可选）

- 含义：生成目标地址时使用的 choices 修改集 ID
- 用途：通过 `ChoicesModifier` 注册的修改集，可以影响地址分配策略（例如偏向平坦映射而非随机分配）
- 默认值：`0`（不应用任何修改）
- 代码位置：`SwitchPrivilegeSolverRISCV.cc:113-114`
- 使用示例：
    ```python
    choices_mod = ChoicesModifier(self.genThread)
    choices_mod.modifyPagingChoices("Page Allocation Scheme", {"RandomFreeAlloc": 0, "FlatMapAlloc": 10})
    params["AddrChoicesModID"] = choices_mod.registerSet()
    ```

#### `InterruptMask`（可选）

- 含义：目标特权级对应的 `xstatus.xIE` 字段值
- 可选值：
    - `0` — 关中断
    - `1` — 开中断
    - `"Same"` — 保持当前值不变
    - `"Flip"` — 翻转当前值（0→1, 1→0）
    - `"Random"` — 随机选择（通过 choices 树 `"Privilege Switch - Interrupt Mask"`）
- 默认值：`"Random"`
- 注意：实际上设置的是 `xPIE` 字段（而非 `xIE`），因为 RISC-V 规范中 `xRET` 指令会将 `xPIE` 复制到 `xIE`
- 代码位置：`SwitchPrivilegeSolverRISCV.cc:361-365`，映射到 UIE/SIE/MIE 三个字段

#### `SUM` / `MXR` / `MPRV`（未实现）

- 源码注释标注为 "*** Not currently supported! ***"
- 这些参数虽然在 `_switchPrivilegeLevel` 的文档中列出，但在 `SwitchPrivilegeSolver::IsTargetStateParameter()` 中只有 `InterruptMask` 被识别（`SwitchPrivilegeSolverRISCV.cc:401`）
- SUM/MXR/MPRV 在 `Setup()` 中被硬编码为 `"Same"`（保持当前值）

## SwitchPrivilegeSolver 求解过程

求解器位于 `riscv/src/SwitchPrivilegeSolverRISCV.cc`，`Solve()` 方法执行以下流水线：

### Step 1: Setup（初始化）

```
Setup() → SetupCurrentState() + SetupDefaultTargetState()
```

1. **读取当前状态** `SetupCurrentState()`（line 334）：
    - 读取当前特权级：`mpGenerator->PrivilegeLevel()`
    - 读取 mstatus 的 6 个字段：UIE, SIE, MIE, SUM, MXR, MPRV
    - 如果寄存器没有值（未初始化），标记为 `MAX_UINT32`
2. **设置默认目标状态** `SetupDefaultTargetState()`（line 344）：
    - 默认目标特权级  Random
    - 通过 choices 树 `"Privilege Switch - Default Target State"` 随机选取默认目标状态值
3. **解析用户参数**（line 81-128）：
    - 遍历参数字典，覆盖默认值
    - SUM/MXR/MPRV 被强制设为 `"Same"`（保持当前值）

### Step 2: ValidateAndGenerateTargetState（确定目标状态）

```
ValidateAndGenerateTargetState()
```

1. 如果目标特权级是 Random，通过 choices 树 `"Privilege Switch - Target Privilege"` 随机选取
2. 对每个状态字段调用 `ComputeTargetStateValue()`（line 431），根据编码值决定：
    - `0` / `1`：直接使用字面值
    - `2`（Same）：使用当前值
    - `3`（Flip）：翻转当前值
    - `4`（Random）：通过对应 choices 树随机选取
    - 如果当前值未初始化（`MAX_UINT32`）且目标是 Same/Flip，退化为 Random

### Step 3: ValidateAndGenerateSwitchScheme（确定切换方案）

```
ValidateAndGenerateSwitchScheme()
```

这是求解器的核心决策逻辑，确定 `InstrSeqCode`：

| 条件                   | InstrSeqCode | 含义              |
| -------------------- | ------------ | --------------- |
| 目标 > 当前（向上切换）        | 1            | 单次 ECALL        |
| 当前 = U(0) 且目标 = M(3) | 3            | 两次 ECALL（U→S→M） |
| 目标 ≤ 当前（向下/平级切换）     | 2            | 直接 xRET         |
**medeleg 检查**（line 170-183）：对于 InstrSeqCode=1 且当前为 U-mode 的情况，检查 `medeleg` 寄存器的 bit 8（0x100）：

- 如果置位：U-mode ECALL 委托给 S-mode → `DataBlockPrivLevel = 1`
- 如果未置位：U-mode ECALL 在 M-mode 处理 → `DataBlockPrivLevel = 3`

### Step 4: ValidateAndGenerateStatusValue（构造 xstatus 值）

```
ValidateAndGenerateStatusValue()
```

1. 根据 `DataBlockPrivLevel` 选择状态寄存器：
    - S-mode → `sstatus`，设置 SPP 字段
    - M-mode → `mstatus`，设置 MPP 字段
2. 根据 `TargetPrivLevel` 决定设置哪些字段（line 225-245）：
    - 目标 U(0)：设置 UIE
    - 目标 S(1)：如果 DataBlockPriv=S 则设 SPIE，否则设 SIE
    - 目标 M(3)：设置 MPIE 和 MPRV
3. 计算最终状态值：
    - 读取当前 xstatus 值
    - 清除目标字段的掩码位
    - 将目标值写入对应字段
    - 对 xPP 字段：直接写入目标特权级值
    - 对 xPIE 字段：使用对应的 xIE 目标值（因为 xRET 会将 xPIE 复制到 xIE）

### Step 5: ValidateAndGenerateTargetAddress（生成目标地址）

```
ValidateAndGenerateTargetAddress()
```

1. 获取目标特权级的 VmMapper
2. 如果 `SkipAddrValidation=1` 且指定了地址：直接使用
3. 否则：用指定地址调用 `VerifyVirtualAddress()` 校验
    - 校验通过：使用指定地址
    - 校验失败或未指定：通过 `VaGenerator` 随机生成一个有效地址

### Step 6: GenerateIntermediateReturnAddress（中间地址）

仅当 `InstrSeqCode=3`（2-ECALL 序列）时执行：

- 在 S-mode 的虚拟地址空间中随机生成一个中间返回地址，是第一次 ECALL（U→S）的返回地址

## 数据块构建

数据块构建在 `GenExceptionAgentRISCV::BuildDataBlock()`（`riscv/src/GenExceptionAgentRISCV.cc:203`）。
### 数据块内容

根据切换方案不同，数据块包含不同的字段：
#### InstrSeqCode=1（单 ECALL）或 InstrSeqCode=2（xRET）
```
偏移 0: xstatus 目标值（sstatus 或 mstatus）
偏移 1: 目标地址（target_addr）
偏移 2: satp 值（页表根地址）
```
#### InstrSeqCode=3（2-ECALL 序列）
```
偏移 0: 中间返回地址（intermediate_ret_addr）  ← 多出的条目
偏移 1: xstatus 目标值
偏移 2: 目标地址
偏移 3: satp 值
```

### 构建过程

1. **获取 satp 值**（line 207-217）：从 VmReloadRegisters 中取出目标特权级对应的 satp 值，切入M态会将satp写0，切入S态会获取原有已配置根页
    
2. **随机初始化寄存器**（line 219-236）：对 action_code 寄存器和 data_block_addr 寄存器进行随机初始化（这些值后续会被覆盖，此处是为了让 ISS 知道寄存器状态）
    
3. **创建 DataBlock 对象**（line 245）：`DataBlock dataBlock(8)` — 对齐粒度为 8 字节
    
4. **填充数据**（line 249-266）：
    - 如果是 2-ECALL 序列，先添加中间返回地址
    - 依次添加 xstatus 值、目标地址、satp 值
    - 每个条目根据 `big_endian` 标志决定字节序
    
5. **分配内存**（line 268-293）：
    - 获取 `DataBlockPrivLevel` 对应的 VmMapper
    - 创建页面请求，设置特权级和访问类型为 Read
    - 如果是 ECALL 序列（非 xRET），标记为 `ViaException`
    - 调用 `dataBlock.Allocate()` 在目标特权级可访问的内存中分配空间
    
6. **返回地址**：数据块的虚拟地址作为返回值

## 切态指令

指令生成在 `SystemCallSequence._genPrivilegeLevelSwitchInstructions()`（`py/riscv/SystemCallSequence.py:143`）。

### InstrSeqCode=1：单次 ECALL（向上切换）

**场景**：S→M, U→S, S→M 等向更高特权级切换

**生成的指令序列**：

```asm
# 1. 设置 action_code 寄存器为 2（Load From Data Block）
LI    x_reg, 2              # genMoveImmediate: 将立即数 2 加载到 action_code 寄存器

# 2. 触发 ECALL
ECALL                        # 生成 ECALL##RISCV 指令
```

**意图**：

- ECALL 触发异常跳转到异常处理器
- 异常处理器读取 action_code=2，执行"从数据块加载"逻辑
- 处理器从数据块加载 xstatus、xepc、satp 到对应 CSR
- 处理器执行 xRET，完成特权级切换并跳转到目标地址

**运行时异常处理器行为**（`EnvironmentCallHandler.py:149-181`，`LOAD_FROM_DATA_BLOCK` 分支）：

```asm
# 在异常处理器内部（已在目标特权级运行）
LD   scratch, [data_block_addr + 0]   # 加载 xstatus 值
CSRW xstatus, scratch                 # 写入 sstatus 或 mstatus
LD   scratch, [data_block_addr + 8]   # 加载目标地址
CSRW xepc, scratch                    # 写入 sepc 或 mepc
LD   scratch, [data_block_addr + 16]  # 加载 satp 值
CSRW satp, scratch                    # 写入 satp
xRET                                  # SRET 或 MRET，完成切换
```

### InstrSeqCode=2：直接 xRET（向下/平级切换）

**场景**：M→S, M→U, S→U, M→M, S→S 等

**生成的指令序列**（`_genXRet()`，line 205-229）：

```asm
# 1. 从数据块加载 xstatus 值
LD   x_action, [x_data_block + 0]     # genLoadGPR: 从数据块偏移 0 加载
CSRW xstatus, x_action                # genWriteSystemRegister: 写入 sstatus/mstatus

# 2. 从数据块加载目标地址
LD   x_action, [x_data_block + 8]     # 从数据块偏移 1 加载（偏移 = index * 8）
CSRW xepc, x_action                   # 写入 sepc/mepc

# 3. 从数据块加载 satp 值
LD   x_action, [x_data_block + 16]    # 从数据块偏移 2 加载
CSRW satp, x_action                   # 写入 satp

# 4. 执行 xRET
SRET  # 或 MRET                        # 根据当前特权级选择
```

**意图**：

- 直接在当前特权级设置好目标状态，然后用 xRET 跳转
- xRET 的语义：从 xepc 恢复 PC，将 xPIE 复制到 xIE，恢复 xPP 记录的特权级
- 这种方式不需要经过异常处理器

**注意**：`_genXRet` 中复用了 action_code 寄存器作为临时寄存器（line 218 注释），减少对额外寄存器的需求。

### InstrSeqCode=3：两次 ECALL（U→M）

**场景**：从 U-mode 直接切换到 M-mode

**为什么需要两次 ECALL？** RISC-V 规范中，U-mode 的 ECALL 要么委托给 S-mode 处理（`medeleg[8]=1`），要么在 M-mode 处理。无论哪种情况，都无法通过单次 ECALL 直接从 U 跳到 M 并设置正确的返回状态。因此框架采用两步走：U→S→M。

**生成的指令序列**：

```asm
# === 第一次 ECALL：U → S ===

# 1. 设置 action_code 为 1（Return to S Mode）
LI   x_action, 1

# 2. 触发第一次 ECALL
ECALL

# --- ECALL 返回后，生成器状态更新 ---
# setPEstate("PrivilegeLevel", 1)   — 内部状态更新为 S-mode
# setPEstate("PC", intermediateRetAddr) — PC 更新为中间返回地址

# 3. 递增数据块指针（跳过中间返回地址条目）
ADDI x_data_block, x_data_block, 8   # genIncrementDataBlockPointer

# === 第二次 ECALL：S → M ===

# 4. 设置 action_code 为 2（Load From Data Block）
LI   x_action, 2

# 5. 触发第二次 ECALL
ECALL
```

**第一次 ECALL 的异常处理器行为**（`RETURN_TO_S_MODE` 分支，`EnvironmentCallHandler.py:99-143`）：

```asm
# 检测当前特权级（S 或 M）
# 对于 S-mode：
CSRR  x_status, sstatus           # 读取 sstatus
LI    scratch, 1
SLLI  scratch, scratch, 8         # bit 8 = SPP 位置
NOT   inv_mask, scratch
AND   x_status, x_status, inv_mask  # 清除 SPP
OR    x_status, x_status, scratch   # 设置 SPP=1（表示来自 U-mode）
CSRW  sstatus, x_status

LD    scratch, [data_block_addr + 0]  # 加载中间返回地址
CSRW  sepc, scratch                   # 写入 sepc
SRET                                  # 返回到 S-mode 的中间地址
```

**第二次 ECALL** 的行为与 InstrSeqCode=1 相同（从数据块加载状态并 xRET 到目标地址）。

`EnvironmentCallHandlerRISCV` 使用 action_code 寄存器区分不同的 ECALL 用途：
    - `1`（RETURN_TO_S_MODE）：2-ECALL 序列的第一步
    - `2`（LOAD_FROM_DATA_BLOCK）：从数据块加载状态并 xRET
    - 其他值：跳过指令返回（no-op）

## 完整的调用链

从 Python 测试模板到最终指令生成的完整调用链：

```
[Python 测试模板]
  self.systemCall({"PrivilegeLevel": 3})
    │
    ▼
[SystemCallSequence.generate()]  py/riscv/SystemCallSequence.py:30
    │
    ▼
[SystemCallSequence._switchPrivilegeLevel()]  line 82
    │
    ├─ 1. self.exceptionRequest("SystemCall", params)
    │     → 通过 pybind11 调用 C++ GenExceptionAgentRISCV::SystemCall()
    │
    ▼
[GenExceptionAgentRISCV::SystemCall()]  riscv/src/GenExceptionAgentRISCV.cc:101
    │
    ├─ 解析 Function="SwitchPrivilegeLevel"
    │
    ▼
[GenExceptionAgentRISCV::SwitchPrivilege()]  line 164
    │
    ├─ 1. SwitchPrivilegeSolver.Solve(params) → 求解切换方案
    │     ├─ Setup()                          — 读取当前状态、解析参数
    │     ├─ ValidateAndGenerateTargetState()  — 确定目标特权级和状态
    │     ├─ ValidateAndGenerateSwitchScheme() — 确定 InstrSeqCode
    │     ├─ ValidateAndGenerateStatusValue()  — 构造 xstatus 值
    │     ├─ ValidateAndGenerateTargetAddress()— 生成/校验目标地址
    │     └─ GenerateIntermediateReturnAddress()— 生成中间地址（如需要）
    │
    ├─ 2. BuildDataBlock(result, vmRegs)       — 在内存中分配数据块
    │
    ├─ 3. BuildRequests(privLevel, addr)       — 创建 PeStateUpdate 记录
    │
    └─ 4. 返回 results 字典给 Python 层
          {RetCode, DataBlockAddr, InstrSeqCode, PrivilegeLevel,
           TargetAddr, IntermediateRetAddr, RecordId,
           DataBlockAddrRegIndex, ActionCodeRegIndex}
    │
    ▼
[回到 SystemCallSequence._switchPrivilegeLevel()]
    │
    ├─ 2. LoadGPR64: 将 DataBlockAddr 加载到 x_data_block 寄存器
    │
    ├─ 3. _genPrivilegeLevelSwitchInstructions():
    │     ├─ Code 1: LI x_action, 2; ECALL
    │     ├─ Code 2: LD/CSRW x3; LD/CSRW xepc; LD/CSRW satp; xRET
    │     └─ Code 3: LI x_action, 1; ECALL; ADDI; LI x_action, 2; ECALL
    │
    ├─ 4. genSequence("UpdatePeState", recordId) — 更新生成器内部状态
    │
    └─ 5. self.updateVm()                        — 刷新 VM 上下文
```


## 数据块消费路径

### xRET 路径（InstrSeqCode=2）

生成器直接在当前特权级生成加载指令，不需要异常处理器参与：

```
生成器（当前 M-mode）
  ├─ LD → mstatus 目标值 → CSRW mstatus
  ├─ LD → 目标地址 → CSRW mepc
  ├─ LD → satp 值 → CSRW satp
  └─ MRET
       ├─ PC ← mepc（目标地址）
       ├─ MIE ← MPIE
       ├─ MPIE ← 1
       ├─ priv ← MPP（目标特权级）
       └─ MPP ← U
```

### ECALL 路径（InstrSeqCode=1 或 3）

```
生成器（当前低特权级）
  ├─ LI x_action, action_code
  └─ ECALL
       │
       ▼ （硬件自动跳转到 xtrap_handler）
  SyncDispatcher
       ├─ 保存调用者寄存器到栈
       ├─ 读取 xcause，提取 exception code
       └─ 跳转到 EnvironmentCallHandlerRISCV
            │
            ├─ action_code == 1?
            │   └─ RETURN_TO_S_MODE:
            │       ├─ 设置 sstatus.SPP = 来源特权级
            │       ├─ 设置 sepc = 数据块[0]（中间返回地址）
            │       └─ SRET → 返回到 S-mode
            │
            ├─ action_code == 2?
            │   └─ LOAD_FROM_DATA_BLOCK:
            │       ├─ LD → sstatus/mstatus = 数据块[0]
            │       ├─ LD → sepc/mepc = 数据块[1]
            │       ├─ LD → satp = 数据块[2]
            │       └─ SRET/MRET → 切换到目标特权级
            │
            └─ 其他:
                └─ 跳过当前指令，返回
```

## 地址翻译（satp） 处理

不同特权级可能使用不同的页表（不同的 `satp` 值）。切换特权级会同步更新satp
`SwitchPrivilegeSolver::ValidateVmContextAndUpdate()`（line 371）：
1. 获取目标特权级的 VmMapper
2. 通过 `GetRegisterReload()` 获取目标状态下的 `satp` 值
3. 将 `satp` 值存入 `mVmReloadRegisters`
4. 在 `BuildDataBlock()` 中将 satp 值写入数据块的最后一个条目

无论哪种指令序列，satp 都会被更新：
- InstrSeqCode=1/3：异常处理器从数据块加载 satp 并写入 CSR
- InstrSeqCode=2：生成器直接生成加载 satp 的指令

