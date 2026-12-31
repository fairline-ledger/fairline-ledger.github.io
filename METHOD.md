# Method and fixed rules

These rules were set before the first signal and do not change during the record.

## Rules

1. Before kick-off only the fingerprint is published.
2. Every sealed signal is opened, including losses and void matches.
3. Lines are added, never edited. A mistake is corrected by a new line that says what changed.
4. A signal counts only if its fingerprint reached GitHub before kick-off. A missed day is marked and never filled in later.
5. Nothing is sold here. No payment links, no bookmaker links, no referral codes.

## How the score is counted

**Hits against break-even.** At a price of 1.50 you need 1 hit in 1.50 tries to break even. Adding 1 / price over all signals gives the number of hits needed. More hits than needed is a gain, fewer is a loss.

**Against the closing price.** The price just before kick-off is the best estimate of the true chance. For each signal: our price multiplied by the closing fair probability, minus one. An average above zero means the prices were good, whatever the luck.

Void matches are opened but not counted.

## Review at 100

After 100 counted signals, one of three things happens.

| Result | Condition |
|---|---|
| The method holds | more hits than needed, and on average at least 1.5% better than the closing price |
| Extended to 200 | at least 1.5% better than the closing price, but not enough hits |
| The method fails | less than 1.5% better than the closing price |

The record stays public in all three cases.

## Start

The record began while this repository was still private, to test the uploads, and was opened to everyone a few days later. Nothing from those days was changed or left out. The Activity page shows when each update arrived.

## Earlier trial

`archive/2026-autumn.jsonl` holds 19 picks from 31 October to 22 November 2026. They came from a different method. 14 of 19 hit, 14.4 were needed. They are kept so that nothing is hidden, and are not part of the score.
