
> 介绍使用 force-riscv进行随机激励开发的基本方法
> 介绍 force-riscv 的框架与实现原理
> 介绍 force-riscv 的修改和开发方案

## Get start

force-riscv使用C++实现指令底层功能，使用python实现用户交互逻辑，用户通过编写py文件，调用force提供的指令生成对象的生成函数来实现汇编激励的生成。force会生成.S汇编文件与.ELF二进制文件，手动将ELF转为HEX文件即可通过run_sim进行co-sim仿真

首先根据以下步骤完成编译并尝试运行demo，然后创建自己需要的case开发目录和文件

```shell
# ==============================
# Masscore_P100 配置方法
# ==============================

# 环境变量与依赖
source source.me

# 编译底层C++代码
make clean
make -j RVA23=1

# demo测试，会在指令命令的路径出输出结果文件
# see README for more specific cmd with more args
force -t py/DV/rct/random/demo_force.py

# 进入case开发目录，仿照demo开发case
cd ./py/DV/rct  # if rct
cd ./py/DV/mct  # if mct
# 找到对应的子目录，创建python文件
```

接着先通过**常用API介绍**章节先了解一下基本的函数使用方法，具备阅读demo的初步认知，然后我们开始解读demo以尝试开发新的激励

```python
## 开头的from <> import <> 导入了必要的组件
## 除了第一段必要的组件外，我们单独导入了P100BasicSequence，以及所有的指令树
from DV.riscv.sequences.BasicSequences import P100BasicSequence
from DV.riscv.trees.instruction_tree import *
from DV.riscv.trees.vector_tree import *

## 首先从P100BasicSequence继承case自己的MainSequence
## case的开发就是在 generate 函数中进行
class MainSequence(P100BasicSequence):
    def generate(self, **kargs):
		    # <your code>
		    # use genInstruction here

# 为P100BasicSequence中提供的公共的用来初始化状态寄存器的函数
# 在最开始调用用来确保能在co-sim中正确运行
self.initCSR() 

# 以下展示了一种生成RV_ALL_NoVector_instructions中随机选取指令生成的办法
# RV_ALL_NoVector_instructions即为指令Tree，可以在下一章节的指令名称查询处查找或者构建想要的指令Tree
for instr in RV_ALL_NoVector_instructions:  # 通过for循环遍历整个Tree
    self.notice(">>>>>> gen {} inst".format(instr)) # force中所有的打印使用该内嵌notice函数实现
    self.genInstruction(instr) # genInstruction，一般情况下没有必要记录返回值

## 文末的也是固定搭配，只需要注意MainSequenceClass指定的是你所编写的class名
MainSequenceClass = MainSequence
GenThreadClass = GenThreadRISCV
EnvClass = EnvRISCV

```

## 基础框架

**Python API** 层为编写测试模板提供用户接口，包含三个子层：

- **`py/base/`** — ISA 无关的框架层：`Sequence`（测试模板基类）、`GenThread`（每线程执行上下文）、`Env`（全局环境）、`ChoicesModifier`（随机偏好修改）、`StateTransitionHandler`（状态转换处理）、`InstructionMap`（加权指令组）

- **`py/riscv/`** — RISC-V 特定扩展：`EnvRISCV`、`GenThreadRISCV`、内存配置模块（`memory.py`、`memory32.py`、`memory39.py`）、`AddressTable` 和 `PcConfig`、`StateTransitionHandlerRISCV`

- **`py/DV/riscv/`** — 设计验证内容：`instruction_tree.py`（带权重的指令分组）、`csr_trees.py`、`vector_tree.py`（指令树）、`rct`、`mct`

**C++ 引擎**分为两层：

- **`base/`** -- ISA 无关的框架层。提供所有核心抽象：指令生命周期、操作数解析、加权随机选择、约束求解、寄存器和内存模型、虚拟内存管理、线程调度。不为 RISC-V 专有，而是通用框架。

- **`riscv/`** -- RISC-V 特定扩展层。每个 RISC-V 类继承自 base 层的基类，并添加 ISA 特定行为（寄存器命名、CSR 处理、页表格式、特权模式、向量扩展、压缩指令）。

Force-riscv的**动态指令生成**体现在其集成了模拟器用来在指令生成过程中实时仿真：**Handcar** 是一个封装了 **Spike RISC-V ISS**（指令集模拟器）的共享库。它提供 C API，用于在指令生成过程中进行指令级协同仿真。每条指令生成后，引擎会步进 ISS 以验证正确性并检测异常。

```
FORCE-RISCV C++ 引擎
  → GenInstructionAgent::StepInstruction()
    → SimApiHANDCAR (SimAPI 实现)
      → handcar_cosim.so C API
        → Spike ISS
          → 步进一条指令
        → 读回寄存器/内存状态
      → 将 ISS 结果与生成器状态进行比对
    → 如果检测到异常：触发异常处理生成
```

**FPIX** 是一个独立的二进制执行引擎，在指令生成**之后**运行。它加载生成的 ELF 文件，按顺序模拟指令执行，并生成 `fpix_sim.log`，其中包含逐条指令的完整执行跟踪，显示寄存器和内存值。FPIX 支持**插件架构**，可进行自定义分析。

FORCE-RISCV 使用三层配置系统：
1. **XML 配置文件**（`config/*.config`）— 静态 ISA 限制、文件路径、默认类映射
2. **回归配置文件**（`utils/regression/config/_*_fcfg.py`）— 回归运行的应用链配置
3. **命令行选项** — 动态覆盖（随机种子、指令数量、仿真标志等）


## 常用文件路径

case开发目录：`force-riscv/py/DV/rct` alias: `torct`，`tomct`
指令名称查询：`force-riscv/py/DV/riscv/trees/*tree.py` alias: `totree`
指令格式查询：`force-riscv/riscv/arch_data/instr/*.xml` alias: `toinst`
寄存器信息查询：`force-riscv/riscv/arch_data/reg/*.xml` alias: `toreg`
P100BasicSequence：`force-riscv/py/DV/riscv/sequences/BasicSequences.py` alias: `toseq`

## 常用API介绍

### 生成指令的基本API：genInstruction()

提供指令名称，force即可自动生成指令信息合理的对应指令
同时也可以手动配置指令信息实现一些约束与场景构造

```python
# 需要指令指令名称
self.genInstruction("ADD##RISCV")

# 自定义寄存器
self.genInstruction("ADD##RISCV", {"rs1":5, "rs2":6})
# eg: 构造数据依赖
self.genInstruction("ADD##RISCV", {"rd":5})
self.genInstruction("ADD##RISCV", {"rs1":5, "rs2":6})

# 指定寄存器值（用处不大）
self.genInstruction("ADD##RISCV", {"rs1": "INT32(0x80000000)", "rs2":"INT32(0x1000-0x2000)"})

# 自定义访存地址
va_target = 0x0000F800C000
self.genInstruction("LD##RISCV", {"LSTarget":va_target})
# 可以构造地址依赖

# CSR指令使用索引指定CSR
self.genInstruction("CSRRC#register#RISCV", {"rs1":0, "csr":0x140})

# search genInstruction in Manual for more args and examples
```

### 寄存器选取与随机赋值：getRandomRegisters()

```python
# 随机选取寄存器号
(reg1, reg2, reg3) = self.getRandomRegisters(3, ”GPR”, ”0”)
reg1 = self.getRandomRegisters(1, ”GPR”, ”0”)[0]

# 产生随机数
# 避免使用python自身的函数来产生随机数
random_val = self.random32(0, 0xFFFFFFFF)
random_val = self.random64(0, 0xFFFFFFFFFFFFFFFF)

# 给寄存器赋值
load_gpr64_seq = LoadGPR64(self.genThread)
load_gpr64_seq.load(reg1, random_val)
```

### 随机选取API：pickWeighted()

基于python字典，key作为选取对象，value作为选取权重

```python
# 自行构建指令合集
# 按权重随机从指令合集生成指令
Instr_dict = {
    "ADD##RISCV":10,
    "LD##RISCV":10,
}
Instr = self.pickWeighted(Instr_dict)
self.genInstruction(Instr)
```

除了随机选取指令，pickWeighted还可以有很多用途
还提供了pickWeightedValue专门用来作为数据的选择

```python
# corner值验证中，随机选取值
corner_data_dict = {
    "0xffffffff":10
    "0x11111111":10
    "0x0-0xffffffff"10
}
corner_value = self.pickWeightedValue(corner_data_dict)
self.genInstruction(Instr,{"rs1":INT32(corner_value)})
```

```python
# 随机选取变量
self.pickWeighted(eval(var)) # string2var
```

### 指令合集：InstructionTree

InstructionTree是force中用来对指令进行分门别类的指令子集，将指令进行分类可以方便随机产生想要的指令范围，目前库中已经完成对P100支持的指令按照了指令集进行分类，并提供了合集

`force-riscv/py/DV/riscv/trees/*_tree.py`

InstructionTree也是通过字典进行实现，给每个指令分配了对应的权重

```python
pickedInst = self.pickWeighted(RV64M_instructions)
self.genInstruction(pickedInst)
```

也可以对已有Tree进行组合，使用pickWeighted进行随机选取

```python
MyDict = {
		"ALU_Int64_instructions":10,
		"ALU_Float_Single_instructions":10
}
pickedDict = self.pickWeighted(Myict)
pickedInst = self.pickWeighted(eval(pickedDict))
self.genInstruction(pickedInst)
```

### 指令序列的载体：Sequence与SequenceLib

测试用例的本体是继承于Sequence的一个class，在其中的generate fucntion中进行指令生成

```python
class MainSequence(Sequence):
		def generate(self, **kwargs):
				self.genInstruction()
```

在实际开发激励过程中，需要继承P100BasicSequence，其中用于封装我们自己实现的公用函数，详情见 `force-riscv/py/DV/riscv/sequences/BasicSequences.py` 的详细注释来了解各个函数的作用。开发过程中可以复用的函数也应当放入其中并写好详细的注释

### 分支跳转指令

FORCE提供了完整的label定义和跳转功能，主要通过`AssemblyHelper`类实现：

1. `clearLabels(routineName)` - 清除之前的label记录，开始新的label会话
2. `genRelativeBranchToLabel(branchOffset, label)` - 生成跳转到label的分支指令
3. `genConditionalBranchToLabel(reg1, reg2, branchOffset, condition, label)` - 生成条件跳转到label
4. `addLabel(label)` - 在当前PC位置定义label
5. `recordBranchToLabel(label, branchOffset)` - 记录跳转到label的分支（供验证）

```python
## === 流程 =======================================
1. clearLabels("")        # 初始化label会话
2. genBranchToLabel(offset, "L1")  # 生成跳转指令
3. ... 生成其他指令 ...
4. addLabel("L1")                  # 定义label位置
5. ... 继续生成指令 ...
## ================================================

## == 实例 =========================================
# 1. 初始化label会话
self.mAssemblyHelper.clearLabels("ClearPageFaultException") # class的名字

# 2. 生成条件跳转到label
self.mAssemblyHelper.genConditionalBranchToLabel(
    pte_reg_index,           # 寄存器1
    scratch_reg_index,       # 寄存器2
    6,                       # 分支偏移（指令数）
    "EQ",                    # 条件：相等，也有NE,LT,GE
    "NOT_V_BIT"             # label名称
)

# 3. 生成一些指令
self.genWritePTE(pte_addr_reg_index, scratch_reg_index)
self.mAssemblyHelper.genReturn()

# 4. 定义label位置
self.mAssemblyHelper.addLabel("NOT_V_BIT")

# 5. 继续生成后续指令
self.mAssemblyHelper.genMoveImmediate(scratch_reg_index, 0)
```

### 特权态切换

force提供了的基础API为`self.systemCall()`, 通过指定`PrivilegaeLevel`编码值来引发切态行为
切态底层行为参考文档: [[KB/priv-switch.md|特权态切换行为详解]]

| 模式                  | 编码  |
| ------------------- | --- |
| U-mode (User)       | 0   |
| S-mode (Supervisor) | 1   |
| M-mode (Machine)    | 3   |
| VS-mode             | 5   |
| VU-mode             | 4   |
```python
# 参数详解，均为可选项
self.systemCall({
    "PrivilegeLevel": 3,                  # 目标特权级
    "TargetAddr": 0x80001000,             # 切态后恢复执行的PC地址，默认随机生成，若指定值生成失败则会重新生成随机地址
    "SkipAddrValidation": 0,              # 是否跳过地址校验
    "AddrChoicesModID": choices_mod_id,   # 指定ChoicesModifier注册的修改集，可以影响地址分配策略
    "InterruptMask": "Random",            # xstatus.xIE，可设置0,1,Same,Flip,Random
})
```

在`P100BaisicSequence`中提供了封装后的特权切换函数

```python

# 指定目标特权态切换
def priv_switch(self, priv_mode) # priv_mode 支持 M,S,U,VS,VU 字符串

	# 获取当前特权态，若重复则不执行,如果是VS/VU, 则会退出当前虚拟机
	self.ExitVirtualMachine(VMID=self.cur_vmid)
	
	# 切态后检查切态是否成功，不成功则报错
	# [notice] >>>>>> checking {} mode
	# [error] Current privilege level and excepted privilege level is mismatch, Actual={}, Expected={}
	self.verify_privilege_level_state(3)
	
	# 切态后会刷页表
	self.genInstruction("XFENCE.XVMA")
	
	# == X -> VS/VU ======================
	# 会先切入S态以创建虚拟机管理程序，保存VMID后切入虚拟态
	self.systemCall({"PrivilegeLevel":1})
	rand_VMID = self.CreateVirtualMachine
	self.cur_vmid = rand_VMID
	self.EnterVirtualMachine(VMID=rand_VMID)
	self.systemCall({"PrivilegeLevel":4})
	
	# == X -> M ==========================
	# 切入M态后会显示得将satp更新为初始化时的satp值
	LoadGPR64(self.genThread).load(satp_reg, self.last_satp_val)
	slef.genInstruction("CSRRW#register#RISCV", {"rs1":satp_reg, "csr":"satp"})


# 随机切态
# 内部调用 priv_swtich()
def random_legal_priv_switch(self) 

	# 会检测当前特权态并打印
	cur_priv_mode = self.getPEstate("PrivilegeLevel")
	# [notice] >>>>>> current priv_mode is {}
	# [notice] >>>>>> switching to {} mode

	# 执行时会根据当前特权态选择可切换的特权态进行随机切换
	# U -> M/S
	# S -> M/U/VS/VU
	# M -> S/U
	# VS -> M/S/VU
	# VU -> M/S/VS
```

### ChoiceModifier（配置选项）

force-riscv中通过加权配置选项（加权随机选择树）进行指令、寄存器行为和功能的配置。`ChoicesModifier` 允许在运行时动态修改加权随机选择树。它通过改变选择树中的权重，从而控制生成器的行为偏好将生成偏好。

**关键文件：** `py/base/ChoicesModifier.py`
**关键类：** `ChoicesModifier`

force-riscv提供了以下几种配置类别

| 配置对象                              | ID  | 配置目标           |
| --------------------------------- | --- | -------------- |
| `modifyOperandChoices`            | 0   | 指令操作数（寄存器、立即数） |
| `modifyRegisterFieldValueChoices` | 1   | 寄存器字段值         |
| `modifyPagingChoices`             | 2   | 分页行为（页面大小、模式）  |
| `modifyGeneralChoices`            | 3   | 通用决策（特权级、异常类型） |
| `modifyDependenceChoices`         | 4   | 指令依赖、相关性       |

基本使用方法如下，所有配置参数详见[[KB/choiceModifier.md|ChoiceModifier配置详解]]

```python
from base.ChoicesModifier import ChoicesModifier

# 通过继承ChoicesModifier并重载update函数，然后在MainSeq中调用与提交（apply&commitSet）
class MyModifier(ChoicesModifier):
    def update(self, **kwargs):
        # 偏向特定寄存器
        self.modifyRegisterFieldValueChoices("GPR", {"x5": 100, "x10": 100})
        # 偏向特定指令
        self.modifyOperandChoices("Instruction", {"ADD##RISCV": 50})
        # 偏向特定页面大小
        self.modifyPagingChoices("PageSize", {"4KB": 100, "2MB": 1})

class MainSequence(P100BasicSequence):
    def generate(self, **kargs):
		# 在 GenThread 初始化阶段应用
		mod = MyModifier(gen_thread)
		mod.apply()  # 调用 update() 然后 commitSet()

		# 手动提交/回退
		cid = mod.commitSet()    # 推送变更，获取提交 ID
		# ... 使用修改后的权重进行生成 ...
		mod.revert(cid)          # 恢复原始权重

		# 多级提交
		cid1 = mod.commitSet()   # 第一组变更
		cid2 = mod.commitSet()   # 第二组变更
		mod.revert(cid2)         # 回退到 cid1 之后的状态
		mod.revert(cid1)         # 回退到原始状态
```