# Four daily grammars: repair complementarity, not a forecast

All four published primary scores reproduced exactly to their documented precision on the same **364 days in 2021** (178 down, 186 up). Same-origin TWIN scored **55.838%**. The union contains **87 distinct TWIN errors repaired by at least one of the four grammars**: 31 down, 56 up. The same candidate menu also contains **110 distinct correct TWIN calls that at least one grammar would overwrite incorrectly**: 70 down, 40 up.

| Frozen grammar | Balanced accuracy | Repairs | Unique repairs in the set | Harms |
|---|---:|---:|---:|---:|
| Half-day path efficiency | 55.642% | 23 | 9 | 24 |
| Ordered draw-up/drawdown | 56.092% | 21 | 0 | 21 |
| Volume/displacement timing | 49.719% | 48 | 16 | 70 |
| Record word | 52.311% | 58 | 22 | 70 |

The ordered draw-up/drawdown arm's 21 repairs are all contained in the record-word arm. The volume/displacement and record-word arms overlap on 28 repairs. Counting every correct repair and refusing every erroneous override leads to **79.600% with the answers already known**. This is a per-decision hindsight ceiling, **not** a trading or forecasting score, and does not change the 55.838% matched reference or demonstrate ≥60%.

The immediate research question is now narrower: can an independent feature distinguish correct overrides from the 110 damaging opportunities? A prospective selector should be fitted on forward-only TRAIN predictions and monitored on a separately frozen pre-2022 cohort, with no reuse of the rankings above to tune the displayed 2021 sample. Compare against same-budget blind overrides rather than promote a grammar on oracle reach. The 2022–2026 reserve remains closed.

To reproduce, fetch the four pinned sources from the protocol under the names in `audit.py`; matching source hashes are enforced. Run `python audit.py <pinned-script-directory> <local-bitstamp-and-twin-corpus>`. The adapter captures each original primary call without altering fitting, and only outputs aggregates.
