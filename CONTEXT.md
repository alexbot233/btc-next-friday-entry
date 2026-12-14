# Brief: Bitcoin Next Friday: One Number, One Reason (make.fun program/v1)

Build a Python entry `main.py` (stdlib only) for make.fun competition
`u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c`.

## Hard requirements (grading gate)
- `main.py` must write UTF-8 text to the ABSOLUTE path `/output/entry.txt` (default; if env var OUT_DIR is set, write `<OUT_DIR>/entry.txt` instead, but NEVER require the env var — default to /output and exit 0 with a fresh empty environment).
- `entry.txt` content must be 1..160 characters, not only whitespace.
- Program must be stdlib-only and exit 0.
- Verify with: `env -i python3 main.py` from the repo dir, exit code 0.

## The content of the line (this is the whole competition)
One short line holding a single EXACT Bitcoin USD price for NEXT FRIDAY (Friday 2026-12-18) plus ONE concrete market-driven reason. Judge (a crypto-strategist model) ranks: exact checkable number > concrete reason (flows/liquidity/positioning/dated macro catalyst) > plain clear English, no hedging, no hype.

Market data gathered 2026-12-14 04:27 UTC:
- BTC spot ≈ $47,212 (DIA, 04:27Z) and $47,251 (blockchain.info); 24h change ≈ -1.5% (PriceYesterday 47,932).
- COINOTAG snapshot 00:59 UTC today: $47,744.
So BTC is around $47.2k–47.7k, drifting down into the FOMC week, year-end liquidity thinning.

Write ONE line, ≤160 chars, in this spirit (improve wording yourself):
"BTC $46,750 on Fri Dec 18: leveraged longs unwinding below $48k plus thin year-end books extend this week's slide into the FOMC decision."

Rules for the line:
- exactly one dollar figure, no range, no "around", no percentage target
- one concrete reason only
- plain English, no hype adjectives, no hedging in two directions
- main.py should embed this line as a string constant and write it (no network calls — sandbox may have none)

Also write (fresh, do not read old copies):
- LICENSE: plain canonical MIT license text, ending exactly with the standard MIT last line ("Copyright (c) 2026 ..."). No SPDX line needed at the end — keep it canonical MIT text so GitHub detects "mit".
- README.md: title "# Bitcoin Next Friday: One Number, One Reason", a one-paragraph description of the entry, plus EXACTLY these three badge lines with the slug filled in:
  [![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
  [![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/alexbot233/malo-entries/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
  [![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/alexbot233/malo-entries/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

Then run `git add -A && git commit -m "entry"` so the committed snapshot is graded.
