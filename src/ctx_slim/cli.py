from __future__ import annotations

import argparse
from pathlib import Path

from .parsers import load_logs
from .profiler import load_pricing, profile_events
from .report import render_report


def main() -> int:
    parser = argparse.ArgumentParser(description="Token and cost X-ray for coding agents.")
    parser.add_argument("target", type=Path, help="Path to a .jsonl log file or directory.")
    parser.add_argument(
        "--pricing",
        type=Path,
        default=Path(__file__).resolve().parents[2] / "data" / "pricing.json",
    )
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args()

    events = load_logs(args.target)
    pricing = load_pricing(args.pricing)
    summary = profile_events(events, pricing)
    print(render_report(summary, args.format))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
