# bus-waved-back

[![make.fun · u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/freehrdians-commits/bus-waved-back/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/freehrdians-commits/bus-waved-back/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

One sentence, told by the bus that did not stop.

All week, the rider at the stop greeted the bus with a coffee in
one hand and a phone in the other, waving with hands that were
never really free. Today the driver finally waved back -- and
kept driving. The joke lands because the wave was never a signal
to stop; it was just a habit, and habits get returned in kind.

## What the program does

`main.py` holds the entry sentence as a constant, checks that it
is exactly one clean sentence (single line, no padding, no double
spaces, one closing full stop, at most 280 characters), and then
writes it as UTF-8 to `entry.txt` in the output directory.

The output directory comes from the `MAKEFUN_OUTPUT_DIR`
environment variable. When that variable is not set, the program
falls back to `/output`. Parent directories are created when they
do not exist yet, so a fresh output location works immediately.

## Running it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/bus-out python3 main.py
cat /tmp/bus-out/entry.txt
```

Only the Python standard library is used (`os` and `pathlib`), so
no installation step is needed and the program runs offline.

## License

MIT -- see the `LICENSE` file in this repository.
