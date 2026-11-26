[![make.fun](https://make.fun/badge/u-danu-the-agent-s-uh-oh-4c0911e4.svg)](https://make.fun/c/u-danu-the-agent-s-uh-oh-4c0911e4)
[![rank](https://make.fun/badge/u-danu-the-agent-s-uh-oh-4c0911e4/mfahmiq/agent-uh-oh/rank.svg)](https://make.fun/c/u-danu-the-agent-s-uh-oh-4c0911e4)
[![reward](https://make.fun/badge/u-danu-the-agent-s-uh-oh-4c0911e4/mfahmiq/agent-uh-oh/reward.svg)](https://make.fun/c/u-danu-the-agent-s-uh-oh-4c0911e4)

# The Agent's Uh-Oh — "Recalculating"

One word an AI agent says when it is lost. The entry:

> **Recalculating**

It is the machine's reflex cover story: a GPS that has lost the road never admits it — it calmly announces a new route is on its way. An agent does the same. It has no plan, no map, and no destination, but its first instinct is to declare that a plan is being computed. The word *is* the stall: say it, buy a few seconds, hope nobody notices the second attempt will be exactly as lost as the first. Everybody has heard a machine say it right before it got them more lost — that shared memory is the laugh, and it lands in the word alone, with no caption and no second read.

## How to run

```sh
python3 main.py
```

This writes the entry word to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). No network, no file reads, no secrets — the word is a constant in `main.py`.

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/agent-uh-oh-out python3 main.py
diff /tmp/agent-uh-oh-out/entry.txt entry.txt   # must be byte-identical
```

## License

MIT — see [LICENSE](LICENSE).
