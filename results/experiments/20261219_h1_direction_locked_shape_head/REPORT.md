# A shape head can improve the next token without altering CUT direction

[Protocol frozen](PROTOCOL.md) at `e48e81e3a93517db4cac7e6b38206fc3b0594ce0`. Reused the exact frozen probability tables and the same 1,459 development hours. Recombined the CUT direction head with shape distributions conditional on each possible direction, without learning new weights. Marginalizing the result verifies CUT probabilities row by row. There were **zero direction changes** to CUT and zero sign ties.

| Conditional shape context added to CUT | Exact 8-class token correct | Token log loss | Range-bit accuracy | Direction balanced accuracy |
|---|---:|---:|---:|---:|
| Unconditional shape | 23.509% | 1.8616 | 48.595% | 58.697% |
| Latest token | 28.581% | 1.8262 | **67.786%** | 58.697% |
| Unordered pair | 28.855% | **1.8255** | 67.169% | 58.697% |
| Ordered pair | **29.198%** | 1.8407 | 64.496% | 58.697% |

The latest-context shape head improves joint loss by **0.035403 nats** on the exact same directional probabilities. Ordered gives the best exact token accuracy, while unordered gives the best log loss. Direction Brier stays **0.241799** in all arms. The unconditional-shape range number is specific to mixing its conditional shape rates with the fixed CUT direction; on raw unconditional margins the range-only majority benchmark is 62.714%, below the latest-head 67.786%. These are separate research outputs, not a directional breakthrough or risk pricing result. An architecture with independent direction and shape heads preserves the useful part of this grammar without letting its weaker direction estimates alter CUT.

Two [matched aggregate executions](output.json); `python run.py <native_2019_hourly_json_dir> <hourly_bank.npz>`. SHA-256 source `e33ba4a43359e53b1bb9c138e003e83dcfeba8276439686bc9cd0821bfda460c`, output `12c851caee1070ad6ef8408cba7b8ef20b03f59b64921ee4da88e014f8106a0a`. No 2020/21 MONITOR scoring or 2022–26 reserve data.
