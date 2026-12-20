from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class TokenEvent:
    agent: str
    model: str
    source: str
    input_tokens: int
    output_tokens: int


def parse_jsonl_file(path: Path) -> list[TokenEvent]:
    events: list[TokenEvent] = []
    name = path.name.lower()
    if "claude" in name:
        default_agent = "claude-code"
    elif "codex" in name:
        default_agent = "codex"
    elif "gemini" in name:
        default_agent = "gemini-cli"
    elif "cursor" in name:
        default_agent = "cursor"
    else:
        default_agent = "unknown"

    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        row = json.loads(line)
        events.append(
            TokenEvent(
                agent=row.get("agent", default_agent),
                model=row.get("model", "default"),
                source=row.get("tool") or row.get("skill") or row.get("file") or "chat",
                input_tokens=int(row.get("input_tokens", 0)),
                output_tokens=int(row.get("output_tokens", 0)),
            )
        )
    return events


def load_logs(target: Path) -> list[TokenEvent]:
    files = [target] if target.is_file() else sorted(target.rglob("*.jsonl"))
    events: list[TokenEvent] = []
    for file in files:
        events.extend(parse_jsonl_file(file))
    return events
