# ctx-slim

[![CI](https://github.com/ajmalcs/ctx-slim/actions/workflows/ci.yml/badge.svg)](https://github.com/ajmalcs/ctx-slim/actions/workflows/ci.yml)
[![Sync Pricing](https://github.com/ajmalcs/ctx-slim/actions/workflows/sync-pricing.yml/badge.svg)](https://github.com/ajmalcs/ctx-slim/actions/workflows/sync-pricing.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Universal token and cost X-ray showing which MCP tool, skill, or file silently eats your coding-agent quota.

## Quickstart

```bash
# Run against sample logs included in this repo
PYTHONPATH=src python3 -m ctx_slim.cli ./tests/sample_logs

# Or install locally with pip / uv
pip install -e .
ctx-slim ./tests/sample_logs --format markdown
```

## Supported Log Parsers

- Claude Code (`claude_code.jsonl`)
- OpenAI Codex CLI (`codex.jsonl`)
- Gemini CLI (`gemini_cli.jsonl`)
- Cursor (`cursor.jsonl`)

## Pricing Data

Model pricing rates are stored in `data/pricing.json` and refreshed weekly via `.github/workflows/sync-pricing.yml`.

## License

MIT © [ajmalcs](https://github.com/ajmalcs)
