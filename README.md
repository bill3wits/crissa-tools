# Crissa Tools

Crissa's toolkit pack: what the agent can look up, remember, show, and do.

## How it stacks

1. **Crissa Core** (`crissa`) — voice, ear, face, Wall, Control Panel, and the Ops brain.
2. **Crissa Tools** (`crissa-tools`, this repo) — 26 tool manifests (`modules/tools/*/tool.json`), the memory index schema, and the toolkit modules. Stacks cleanly on Crissa Core and uses Ops.
3. **Krew** (`krew`) — operational crew plugin + board skills. Stacks cleanly on top of Crissa Tools.

## Install

```bash
./install.sh
```

By default this installs manifests and initializes the memory index under `~/.crissa` (override with `--home DIR` or `CRISSA_HOME`). It starts no service and downloads no model.

## Licences and credits

See [LICENSE](LICENSE), [NOTICE](NOTICE), [CREDITS.md](CREDITS.md), and [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
