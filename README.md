<div align="center">

# ctx-slim

**Universal token and cost profiler for coding-agent JSONL logs.**

[![CI](https://github.com/ajmalcs/ctx-slim/actions/workflows/ci.yml/badge.svg)](https://github.com/ajmalcs/ctx-slim/actions/workflows/ci.yml)
[![Daily Pricing Sync](https://github.com/ajmalcs/ctx-slim/actions/workflows/sync-pricing.yml/badge.svg)](https://github.com/ajmalcs/ctx-slim/actions/workflows/sync-pricing.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)
[![Python](https://img.shields.io/badge/python-%3E%3D3.10-3776AB?logo=python&logoColor=white)](./pyproject.toml)

</div>

---

## Why This Exists

Coding agents silently burn quota across large file reads, verbose MCP tool responses, and repeated context windows — and each tool logs usage differently. `ctx-slim` parses JSONL logs from Claude Code, Codex, Cursor, and Gemini CLI into one local breakdown showing exactly which tool, skill, or file dominates token spend.

## Quickstart (under 60 seconds)

```bash
git clone https://github.com/ajmalcs/ctx-slim.git
cd ctx-slim
pip install -e .

# Profile included sample logs as a Markdown table
ctx-slim ./tests/sample_logs --format markdown

# Emit machine-readable JSON
ctx-slim ./tests/sample_logs --format json
```

Actual output on `./tests/sample_logs`:

```markdown
| Source | Agent | Calls | Input Tokens | Output Tokens | Est. Cost (USD) |
| --- | --- | ---: | ---: | ---: | ---: |
| `package-lock.json` | claude-code | 1 | 24,500 | 140 | $0.0756 |
| `mcp:github.search_code` | claude-code | 1 | 18,400 | 620 | $0.0645 |
| `mcp:docs.read` | gemini-cli | 1 | 12,100 | 480 | $0.0175 |
| `repo-refactor` | codex | 1 | 9,200 | 1,350 | $0.0219 |
| `src/app.tsx` | cursor | 1 | 6,800 | 910 | $0.0104 |
```

## How It Works

```mermaid
flowchart LR
  A["*.jsonl Log File or Directory"] --> B["parsers.load_logs()"]
  P["data/pricing.json"] --> C["profiler.load_pricing()"]
  B --> D["profiler.profile_events()"]
  C --> D
  D --> E["report.render_report()"]
  E --> F["Markdown Table / JSON Output"]
  G["Daily Sync Workflow (04:00 UTC)"] --> P
  G --> D
```

## Core Features

- **Zero-dependency Python CLI**: installs cleanly with `pip install -e .` and runs entirely locally.
- **Multi-agent JSONL parsing**: infers `claude-code`, `codex`, `gemini-cli`, or `cursor` from filename when `agent` is omitted, and attributes tokens to `tool`, `skill`, `file`, or `chat`.
- **Configurable pricing table**: reads per-1M input/output token rates from [`data/pricing.json`](./data/pricing.json) (or any custom file via `--pricing`).
- **Two output modes**: `--format markdown` for terminal/PR inspection and `--format json` for downstream scripts.
- **Automated daily pricing & regression sync** (`.github/workflows/sync-pricing.yml`, `04:00 UTC`): validates `data/pricing.json` schema and non-negative rates, runs both `--format markdown` and `--format json` regression checks against `tests/sample_logs`, and commits only when real diffs exist.

## Setup & Configuration Guide

### Prerequisites
- Python `>= 3.10`

### Local Development
```bash
pip install -e .
```

### CLI Usage & Flags
```text
ctx-slim <target> [--pricing PATH] [--format {markdown,json}]
```

| Argument / Flag | Default | Description |
| :--- | :--- | :--- |
| `target` | required | Path to a `.jsonl` log file or directory scanned recursively (`*.jsonl`). |
| `--pricing` | `data/pricing.json` | Custom JSON pricing configuration file. |
| `--format` | `markdown` | Report output format: `markdown` or `json`. |

### Pricing Configuration Format
```json
{
  "updated_at": "2026-12-19",
  "models": {
    "default": {
      "input_per_1m": 3.0,
      "output_per_1m": 15.0
    },
    "claude-sonnet": {
      "input_per_1m": 3.0,
      "output_per_1m": 15.0
    }
  }
}
```

### Running Regression Checks
```bash
ctx-slim ./tests/sample_logs --format markdown
ctx-slim ./tests/sample_logs --format json | python -m json.tool
```

## Roadmap

- Add unit tests verifying token aggregation and cost calculations across every sample log fixture.
- Support additional coding-agent JSONL formats and context-window size metadata in `data/pricing.json`.
- Add threshold flags for flagging single sources exceeding a configured token or cost budget in CI.

## Contributing

Contributions are welcome — see [CONTRIBUTING.md](./CONTRIBUTING.md) for how to add log parsers, fixtures, and pricing updates.

## License

Released under the [MIT License](./LICENSE).
