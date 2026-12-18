# Lagged alternate venue does not improve the BTC H+1 reference

[Protocol frozen](PROTOCOL.md) at `6c5a3d132a539a7f7a9a053a30e1b19d41ae8731`. 539 training origins (November 2019), 741 December development origins on exactly common clocks and frozen labels. One shared origin whose target closes at the split was excluded. The candidate uses only complete Binance BTC/USDT blocks ending at least one full hour before the origin; results are for the existing Bitstamp BTC/USD target.

| December 2019 | Balanced accuracy | Reference repairs / harms | Paired day-block lower gain against CUT |
|---|---:|---:|---:|
| CUT | 60.861% | 0 / 0 | 0.000 pp |
| Static range and volume | 59.126% | 66 / 79 | −4.744 pp |
| Real alternate venue (includes return) | 59.261% | 72 / 84 | −4.642 pp |
| Same features one week stale | 59.796% | 36 / 44 | −3.009 pp |

The extra venue loses **1.600 points** to CUT and **0.535** to the stale control. The baseline above 60% is only the existing reference on a small month-specific development cut, **not** a threshold confirmation. No promotion or re-optimization on December. Historical receipt is not verified; no 2020/21 MONITOR scoring or reserve access.

Reproduce with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive_dir> <hourly_bank.npz>`. [Aggregate outputs](output.json) matched across two runs. Source SHA-256 `a01ee2749d7ed2bc2101eff3cb6d32de758c4c6cabade14f32a2f2a79b499d8c`, output `f18d08b1d9803b6d8f4b00f06869dc68b761e2df13591f63a6f45d35e45bb1f2`. Archive and bank hashes are in the output.
