# Previous-token hysteresis: the causal segmentation contract passes

[Protocol frozen](PROTOCOL.md) at `9a561fa665dd73a01e5c601922a552fd6d21d521`. All 6,561 length-eight ternary words and all **59,049 prefixes** (including empty and complete) preserve completed tokens under extension. There are 10,305 emitted tokens across the full words: 6,192 close on a barrier and 4,113 on the duration cap. On **4,142** words, the boundaries differ from fixed-width blocks. Separate checks found no gaps, overlaps, incorrect sums or missed stop.

Witness: after a positive completed token the common suffix `[-1,-1,-1,0,0]` reverses and closes at step **2**; after a negative completed token the same suffix continues and closes at step **3**. The rule was decided before either suffix. No unresolved token is emitted, avoiding artificial end-of-file closes. Two exact repeat runs give identical [aggregates](output.json); reproduce with `node run.js`.

Apply only to same-clock H+1 or J+1 outcomes in any future market study; do not score only favorable events or shift the target to a variable token horizon. This is a finite fixture, not a proof over all streams, not a BTC prediction and not use of the reserve.
