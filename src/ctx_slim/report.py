from __future__ import annotations

import json
from typing import Any


def render_report(summary: list[dict[str, Any]], fmt: str = "markdown") -> str:
    if fmt == "json":
        return json.dumps(summary, indent=2)
    lines = [
        "| Source | Agent | Calls | Input Tokens | Output Tokens | Est. Cost (USD) |",
        "| --- | --- | ---: | ---: | ---: | ---: |",
    ]
    for row in summary:
        lines.append(
            f"| `{row['source']}` | {row['agent']} | {row['calls']} | "
            f"{row['input_tokens']:,} | {row['output_tokens']:,} | ${row['cost_usd']:.4f} |"
        )
    return "\n".join(lines)
