# Agent OS Agents

这个目录把 `docs/agent_os_weapon_system_methodology.md` 拆成可直接调用的 Agent 资产。

## 快速调用

列出所有 Agent:

```bash
python3 scripts/agent_cli.py list
```

查看某个 Agent:

```bash
python3 scripts/agent_cli.py show A08
```

生成某个 Agent 的可复制提示词:

```bash
python3 scripts/agent_cli.py prompt A08 --business "我要梳理一个农食冷链业务，从采购、仓储、运输到门店交付"
```

生成完整 Loop-to-Goal 总控提示词:

```bash
python3 scripts/agent_cli.py loop --business "我要做一个制造业质量管理系统，覆盖工厂、产线、质检员、设备和返工流程"
```

也可以从文件读取业务描述:

```bash
python3 scripts/agent_cli.py loop --business-file agents/templates/business_input.md
```

## 文件说明

- `registry.json`: 所有 Agent 的机器可读注册表。
- `loop_to_goal_orchestrator.md`: 总控编排 Agent，用来从业务描述一路执行到 Goal。
- `templates/business_input.md`: 业务导入输入模板。
- `templates/agent_output_contract.md`: Agent 输出契约模板。
- `scripts/agent_cli.py`: 直接调用 Agent 的命令行工具。

## 推荐使用顺序

1. 先用 `loop` 生成完整总控提示词。
2. 进入具体环节后，用 `prompt Axx` 调用单个 Agent。
3. 每次输出都按 `agent_output_contract.md` 验收。
4. 成熟后把行业沉淀到 `industry_plugin` 结构里。
