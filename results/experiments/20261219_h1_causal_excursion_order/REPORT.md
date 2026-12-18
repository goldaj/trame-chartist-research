# H+1 BTC: ordered excursions beat the static fit but not the reversal convincingly

[Protocol frozen](PROTOCOL.md) at `c44313ed055bbfe13fa1d3813318c79937f63c50`. Fit on 17,517 hourly origins from 2017–18; score on 8,760 aligned 2019 development origins. Every development label re-derived from the close series matches the frozen reference. No 2020/21 MONITOR scoring and no 2022–26 reserve.

| 2019 candidate | Balanced accuracy | Corrections / harms vs CUT | 5th percentile of paired weekly gain vs CUT |
|---|---:|---:|---:|
| CUT | 57.282% | 0 / 0 | 0.000 pp |
| Static refit | 56.978% | 323 / 335 | −0.715 pp |
| Excursion order | 57.598% | 389 / 348 | −0.203 pp |
| Reversed increments | 57.573% | 370 / 331 | −0.173 pp |

Excursions beat the static refit by **0.619 point** (paired lower **+0.103**), but beat the reversal by only **0.025 point** (lower **−0.168**) and the original CUT difference **+0.316** has a negative lower bound. The same increments in reverse preserve the endpoint and range, and largely retain the apparent gain. The precommitted promotion gate fails. Do not treat this as new predictive evidence for temporal ordering or retune it on 2019.

Reproduce: `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <recovery_root> <frozen_hourly_bank.npz>`. Two byte-identical [outputs](output.json); code SHA-256 `c28ede9820897be2a83eae860a353d65a14a4c932f6c8dee5f62375622e2a8b4`, output `e67c2e170fd3fe817583fed1da015fa087e1645a7e3c054803803f0d6f30179e`. Input hashes and counts are in the output.
