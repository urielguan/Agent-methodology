# Agent-methodology (Agent OS 业务武器系统方法论)

这是基于 **Agent OS (Agent 操作系统) / 业务武器系统方法论** 的开源/私有实现与编排工具。
本项目提供了一套将复杂的行业业务场景（如制造、农业、物流、医疗等）进行结构化解构，并自动生成、组装及运行具备组织边界、角色权限、价值闭环与审计证据的 AI Agent 系统的完整框架。

## 核心设计理念

传统的 AI 应用开发往往局限于“聊天机器人”或“单任务执行脚本”，难以应对复杂的企业级协作。本项目秉持 **“不要从 Agent 开始设计业务，而要从业务边界开始设计 Agent”** 的理念，将业务定义为：

$$\text{Agent} = \text{Identity 身份} + \text{Role 角色} + \text{Goal 目标} + \text{Activity 活动} + \text{Tool 工具} + \text{Permission 权限} + \text{Context 上下文} + \text{Memory 记忆} + \text{Feedback 反馈} + \text{Governance 治理}$$

通过 **五层业务建模法 (ATLAS-18)** 与 **T-O-P-S-E-A 活动原子法**，我们将业务拆解为可治理、可授权、可执行、可审计的单元。

## 项目结构

- [agents/](file:///Users/uriel/Desktop/myself/Ai%E9%A1%B9%E7%9B%AE/OS/agents)
  - [registry.json](file:///Users/uriel/Desktop/myself/Ai%E9%A1%B9%E7%9B%AE/OS/agents/registry.json): 所有 Agent 的结构化描述注册表。
  - [loop_to_goal_orchestrator.md](file:///Users/uriel/Desktop/myself/Ai%E9%A1%B9%E7%9B%AE/OS/agents/loop_to_goal_orchestrator.md): Loop-to-Goal 闭环总控编排 Agent 的 Prompts 模板。
  - [templates/](file:///Users/uriel/Desktop/myself/Ai%E9%A1%B9%E7%9B%AE/OS/agents/templates):
    - [business_input.md](file:///Users/uriel/Desktop/myself/Ai%E9%A1%B9%E7%9B%AE/OS/agents/templates/business_input.md): 业务输入模板。
    - [agent_output_contract.md](file:///Users/uriel/Desktop/myself/Ai%E9%A1%B9%E7%9B%AE/OS/agents/templates/agent_output_contract.md): Agent 输出契约模板。
  - [README.md](file:///Users/uriel/Desktop/myself/Ai%E9%A1%B9%E7%9B%AE/OS/agents/README.md): 详细的 Agent 使用说明。
- [docs/](file:///Users/uriel/Desktop/myself/Ai%E9%A1%B9%E7%9B%AE/OS/docs)
  - [agent_os_weapon_system_methodology.md](file:///Users/uriel/Desktop/myself/Ai%E9%A1%B9%E7%9B%AE/OS/docs/agent_os_weapon_system_methodology.md): 完整、详尽的方法论白皮书（约1800+行），涵盖三图联邦、RACI 权限控制、PDCA 闭环等深度技术细节。
- [scripts/](file:///Users/uriel/Desktop/myself/Ai%E9%A1%B9%E7%9B%AE/OS/scripts)
  - [agent_cli.py](file:///Users/uriel/Desktop/myself/Ai%E9%A1%B9%E7%9B%AE/OS/scripts/agent_cli.py): 辅助使用的 CLI 工具，可将 registry 中的 Agent 声明直接渲染为高可读的 Agent Prompts。

## 快速上手

本项目提供了一个轻量级的命令行工具 `scripts/agent_cli.py`。该工具不会直接调用 LLM，而是按照方法论渲染出标准的、可复制的 Prompt，供您粘贴给 GPT-4、Claude 或任何大模型/Agent 运行器使用。

### 1. 列出所有注册的 Agent
```bash
python3 scripts/agent_cli.py list
```

### 2. 渲染特定 Agent 的 Prompt
```bash
python3 scripts/agent_cli.py prompt A08 --business "农食冷链业务，从采购、仓储、运输到门店交付"
```

### 3. 生成完整 Loop-to-Goal 总控 Prompt
```bash
python3 scripts/agent_cli.py loop --business "制造业质量管理系统，覆盖工厂、产线、质检员、设备和返工流程"
```

---
详细的方法论定义和各层设计，请参阅 [docs/agent_os_weapon_system_methodology.md](file:///Users/uriel/Desktop/myself/Ai%E9%A1%B9%E7%9B%AE/OS/docs/agent_os_weapon_system_methodology.md)。
