#!/usr/bin/env python3
"""Small CLI for using the Agent OS registry.

It does not call an LLM by itself. It renders the exact agent prompt you can
send to Codex, ChatGPT, an internal agent runner, or any orchestration layer.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = ROOT / "agents" / "registry.json"
ORCHESTRATOR_PATH = ROOT / "agents" / "loop_to_goal_orchestrator.md"
METHODOLOGY_PATH = ROOT / "docs" / "agent_os_weapon_system_methodology.md"
OUTPUT_CONTRACT_PATH = ROOT / "agents" / "templates" / "agent_output_contract.md"


def load_registry() -> dict:
    with REGISTRY_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def find_agent(registry: dict, query: str) -> dict:
    q = query.lower()
    for agent in registry["agents"]:
        if q in {agent["id"].lower(), agent["slug"].lower(), agent["name"].lower()}:
            return agent
    matches = [
        agent for agent in registry["agents"]
        if q in agent["name"].lower() or q in agent["slug"].lower()
    ]
    if len(matches) == 1:
        return matches[0]
    if matches:
        names = ", ".join(f'{a["id"]}:{a["slug"]}' for a in matches)
        raise SystemExit(f"Ambiguous agent query. Matches: {names}")
    raise SystemExit(f"Agent not found: {query}")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def get_business_text(args: argparse.Namespace) -> str:
    if getattr(args, "business_file", None):
        return read_text(Path(args.business_file).expanduser().resolve()).strip()
    return (getattr(args, "business", None) or "").strip()


def cmd_list(args: argparse.Namespace) -> None:
    registry = load_registry()
    for agent in registry["agents"]:
        print(f'{agent["id"]}  {agent["slug"]:<28} {agent["name"]}')


def cmd_show(args: argparse.Namespace) -> None:
    registry = load_registry()
    agent = find_agent(registry, args.agent)
    print(json.dumps(agent, ensure_ascii=False, indent=2))


def render_agent_prompt(agent: dict, business: str = "") -> str:
    inputs = "\n".join(f"- {item}" for item in agent["inputs"])
    outputs = "\n".join(f"- {item}" for item in agent["outputs"])
    handoff = "\n".join(f"- {item}" for item in agent.get("handoff_to", []))
    contract = read_text(OUTPUT_CONTRACT_PATH).strip()
    business_block = business or "[在这里粘贴业务描述、流程、角色、目标或你要该 Agent 处理的问题]"
    return f"""# {agent["id"]} {agent["name"]}

你现在扮演 `{agent["name"]}`。

## Mission
{agent["mission"]}

## Use When
{agent["use_when"]}

## Layer
{agent["layer"]}

## Required Inputs
{inputs}

## Required Outputs
{outputs}

## Handoff Candidates
{handoff if handoff else "- 无"}

## Operating Rules
- 按 `docs/agent_os_weapon_system_methodology.md` 的方法论执行。
- 不要只解释概念，要输出可执行结构。
- 如果信息缺失，先列出缺失问题，再基于合理假设继续。
- 输出必须能进入下一轮 Agent 或 Loop-to-Goal 流程。
- 所有关键动作都要说明责任主体、权限边界、证据和验收标准。

## Business Context
{business_block}

## Output Contract
{contract}
""".strip()


def cmd_prompt(args: argparse.Namespace) -> None:
    registry = load_registry()
    agent = find_agent(registry, args.agent)
    print(render_agent_prompt(agent, get_business_text(args)))


def cmd_loop(args: argparse.Namespace) -> None:
    business = get_business_text(args) or "[在这里输入业务描述]"
    orchestrator = read_text(ORCHESTRATOR_PATH).strip()
    print(f"""{orchestrator}

## Project Methodology

使用方法论文档:
`{METHODOLOGY_PATH.relative_to(ROOT)}`

## Business Description

{business}
""".strip())


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Agent OS registry CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    list_parser = sub.add_parser("list", help="List all agents")
    list_parser.set_defaults(func=cmd_list)

    show_parser = sub.add_parser("show", help="Show one agent as JSON")
    show_parser.add_argument("agent", help="Agent id, slug, or name")
    show_parser.set_defaults(func=cmd_show)

    prompt_parser = sub.add_parser("prompt", help="Render a callable agent prompt")
    prompt_parser.add_argument("agent", help="Agent id, slug, or name")
    prompt_parser.add_argument("--business", help="Business description text")
    prompt_parser.add_argument("--business-file", help="Path to business description file")
    prompt_parser.set_defaults(func=cmd_prompt)

    loop_parser = sub.add_parser("loop", help="Render Loop-to-Goal orchestrator prompt")
    loop_parser.add_argument("--business", help="Business description text")
    loop_parser.add_argument("--business-file", help="Path to business description file")
    loop_parser.set_defaults(func=cmd_loop)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
