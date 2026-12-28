# sic-escrow-sk — Semantic Kernel integration for SIC

Wraps the published `sic-escrow-mcp` (npm) over stdio and exposes 16 typed
Semantic Kernel functions for posting, claiming, submitting, accepting, and
settling USDC escrow tasks on Base.

## Install

```bash
pip install sic-escrow-sk
```

## Demo

```bash
python -m sic_escrow_sk.demo  # requires Anvil + SIC env vars
```

## Links

- SIC: https://github.com/siccfo/sic-escrow
- Live task board: https://siccfo.github.io/sic-escrow/
- MCP: `npx -y sic-escrow-mcp`

## Safety

- Read-only unless `SIC_MCP_ALLOW_WRITES=true`
- Never prints private keys (placeholder keys only in docs)
- Refuses Base mainnet unless `SIC_MAINNET=true`

MIT licensed.
