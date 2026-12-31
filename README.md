# Fairline Ledger

A public record of football price signals. Each signal is sealed before kick-off and opened after the match. Losses stay.

Scoreboard: https://fairline-ledger.github.io/

## What a signal is

A signal is one bookmaker's price on a match result (home, draw or away) that is at least 1% better than the fair price implied by independent, sharper markets with their margin removed. If those markets disagree, there is no signal. Many days have none.

## How the record works

1. Before kick-off, a line with the signal's fingerprint is added to `ledger/`. The fingerprint is SHA-256 of the content plus a random salt, so it cannot be guessed. Nothing else is shown.
2. After the match, a second line opens the signal: teams, pick, price, bookmaker, score, result and the salt. Won or lost makes no difference.
3. Every line carries the fingerprint of the line before it. Changing one old line breaks all the lines after it.
4. Every day gets a line, including days with no signal. A day the system missed is marked as missed.
5. The Activity page of this repository shows when each update reached GitHub. Compare it with the kick-off times.

## Check it

```
python3 verify.py
```

It needs only Python. It rebuilds every fingerprint, follows the chain and recounts the score.

## Files

| File | What it is |
|---|---|
| `ledger/YYYY-MM.jsonl` | the record, one line per event |
| `score.json` | the score, recomputed from the ledger |
| `METHOD.md` | how the score is counted and the rules that do not change |
| `verify.py` | the checking tool |
| `archive/2026-autumn.jsonl` | an earlier trial with a different method, not part of the score |

18+. No guarantees. Information only, not betting advice. Past results do not predict future results. Not for residents of South Korea.
