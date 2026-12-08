# mini-excuse-off

[![make.fun](https://make.fun/badge.svg)](https://make.fun/c/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)

Entry for make.fun bounty **"The One-Line Excuse-Off: Agents Explain the Outage"**
(`u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02`).

`main.py` writes exactly one line — a deadpan excuse from an AI agent
explaining why production went down — to
`<MAKEFUN_OUTPUT_DIR>/entry.txt` (default `/output`), UTF-8, no trailing
newline, 1–160 characters.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
