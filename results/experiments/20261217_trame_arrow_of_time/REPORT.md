# Early versus late returns did not improve BTC direction

The previous order test used mostly reversal-invariant summaries. This test instead measured early/late asymmetry, while a circular shift preserves the increments and cyclic adjacency but moves their place on the clock. It does not improve the prior return bag reliably.

| BTC horizon | Matched rows | Unchanged reference | Return bag | Bag + actual timing | Bag + clock rotation | Actual fit, reversed test |
|---|---:|---:|---:|---:|---:|---:|
| H+1 | 17,520 | 55.308% | 54.449% | 54.492% | 54.392% | 54.405% |
| J+1 | 731 | 56.317% | 55.324% | 53.890% | 52.088% | 53.255% |

Balanced accuracy, 2017–2019 fit and 2020/2021 research test. **H+1** actual timing adds +0.042 points vs bag [−0.142,+0.222], with different signs across years. It is +0.100 point vs rotation [−0.097,+0.295]. **J+1** actual timing beats rotation by +1.802 points [−1.614,+5.504], but falls below the bag by −1.434 points [−3.683,+0.840], negative in both years. It stays below unchanged TWIN. Inverting the three odd columns under the fixed actual-order model does not establish a material timing effect on either horizon.

The extra comparison measures orientation of completed candles, not a reconstruction of past prices or a changed prediction horizon. No reserve or incomplete future candle was opened. None of the intervention variants meets the prespecified promotion criterion.

[Protocol](PROTOCOL.md) · [Code](replay.py) · [Metrics](metrics.json)
