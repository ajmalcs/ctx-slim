from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

from .parsers import TokenEvent


def load_pricing(pricing_path: Path) -> dict[str, dict[str, float]]:
    return json.loads(pricing_path.read_text(encoding="utf-8")).get("models", {})


def profile_events(events: list[TokenEvent], pricing: dict[str, dict[str, float]]) -> list[dict[str, Any]]:
    conn = sqlite3.connect(":memory:")
    conn.execute(
        """
        CREATE TABLE events (
            agent TEXT,
            model TEXT,
            source TEXT,
            input_tokens INTEGER,
            output_tokens INTEGER,
            cost_usd REAL
        )
        """
    )
    default_rate = pricing.get("default", {"input_per_1m": 3.0, "output_per_1m": 15.0})
    for ev in events:
        rate = pricing.get(ev.model, default_rate)
        cost = (ev.input_tokens / 1_000_000.0) * rate["input_per_1m"] + (
            ev.output_tokens / 1_000_000.0
        ) * rate["output_per_1m"]
        conn.execute(
            "INSERT INTO events VALUES (?, ?, ?, ?, ?, ?)",
            (ev.agent, ev.model, ev.source, ev.input_tokens, ev.output_tokens, cost),
        )

    rows = conn.execute(
        """
        SELECT source, agent, SUM(input_tokens), SUM(output_tokens), SUM(cost_usd), COUNT(*)
        FROM events
        GROUP BY source, agent
        ORDER BY SUM(input_tokens + output_tokens) DESC
        """
    ).fetchall()
    conn.close()
    return [
        {
            "source": r[0],
            "agent": r[1],
            "input_tokens": r[2],
            "output_tokens": r[3],
            "total_tokens": r[2] + r[3],
            "cost_usd": round(r[4], 6),
            "calls": r[5],
        }
        for r in rows
    ]
