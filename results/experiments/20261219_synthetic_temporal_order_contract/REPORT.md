# Synthetic control passes: order signal is recovered when present, not on independent labels

[Protocol frozen](PROTOCOL.md) at `ea29b930e1cdb37d2de1b8fc66316be79254812e`. 16,384 fixed synthetic examples (8,192 training, 8,192 test). Forward and reversed increments map to exactly **one static token**, while the extremum location recovers the order bit in **16,384/16,384** paths.

| Token | Known signal (65% expected) | Independent label |
|---|---:|---:|
| Static invariants | 50.000% | 50.000% |
| Order | 63.952% | 50.068% |
| Order after within-block permutation | 50.166% | 50.000% |

The known-signal order score has a **62.600%** one-sided Hoeffding lower bound with class counts conditioned on the held-out labels. All pre-set checks pass. This is a pipeline sanity fixture: it shows what a meaningful positive/negative control looks like, not that any specific BTC grammar or 60% market target works. The two order sequences share the same multiset, so uniformly shuffling their increments removes the constructed order information by design. No market data or reserve used.

Run `node run.js`; [aggregate output](output.json) matched byte for byte in two executions of the same JavaScript logic.
