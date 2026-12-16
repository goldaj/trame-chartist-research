# The actual Coinbase menu tops out at 55.364% in hindsight

On the frozen 17,520-hour BTC H+1 2020–21 panel, a selector with the answers could score **55.364%** by choosing from CUT and the three already-fitted specialists. CUT alone: **55.308%**. The previously reported **61.721%** instead assumes one can reverse every CUT error on a data-covered hour, even if none of the actual candidates emits the reverse decision. It is a coverage-only upper limit, not a forecast and not the menu oracle.

| Slice | Hours | CUT | Actual menu with answers | Arbitrary reversal on covered hours |
|---|---:|---:|---:|---:|
| 2020–21 | 17,520 | 55.308% | 55.364% | 61.721% |
| 2020 | 8,760 | 56.830% | 56.887% | 62.933% |
| 2021 | 8,760 | 53.807% | 53.863% | 60.536% |
| New coverage only | 1,304 | 57.448% | 57.830% | 100.000% |

The three specialists cover only **10 distinct CUT mistakes of 1,124** on eligible hours: 2 down and 8 up. Four are repaired by all three; 2 only by Bitstamp, 3 only by the delayed comparison and 1 by the fresh and delayed arms jointly. The fresh basis adds **no exclusive repair**. A score of 60% would still require at least **794 additional distinct perfect changes**, even if every extra fix were weighted like the minority class and incurred no errors. The fresh model's actual accuracy remains 55.290% overall and 57.139% on new hours. Improving the selector among these frozen streams cannot close the gap: first find signals that propose new correct decisions. This does not rule out different learning from the same raw source.

[Protocol](PROTOCOL.md) 8381d78eb3a4cf1ef852585ad18a8c4496e1bf0f. Read the fitted predictions of the pinned [extension replay](../20261216_trame_h1_basis_extension_replay/REPORT.md), assert its aggregates exactly match the frozen file, and OR the three actual successes with CUT. Same labels, fixed class weights. No model selection, no updated parameters, no reserve, two byte-identical [aggregate replays](metrics.json). [Code](run.py): use the extension script and its original metrics before the usual replay arguments; all cached market data stay private.