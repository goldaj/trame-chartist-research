# Pair-specific router: hourly zero overrides, only three on the daily replay

[Protocol frozen](PROTOCOL.md) at `9da21911f78b82873ea308586822ac93cd3229be`. 2019 DEV only, 8,760 H+1 and 365 J+1 decisions. A fixed pair chosen on 2017–18 disagrees with the reference on 3,345 hourly and 114 daily decisions; those spaces contain 1,514 and 56 errors respectively. Actual scores use the full dated cohorts, not those selected denominators.

| Horizon | Reference | Confidence only | Confidence + expert flags | Full margin features |
|---|---:|---:|---:|---:|
| H+1 | 57.282% | 57.282% | 57.282% | 57.282% |
| J+1 | 52.500% | 52.500% | 52.500% | 53.315% |

Hourly equality is **zero overrides**, not validation of a correction signal. For J+1 the full arm changes exactly **three** decisions, all repairs, compared with zero in both controls. Nevertheless the paired weekly 5th percentile is **0.000 point**, not strictly positive, and this result relies on just three past events. No promotion and no threshold tuning. The score for the fixed pair with hindsight is not a forecast and should not be used to market the router.

Reproduce with one CPU thread: `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py hourly.npz daily.npz`. Two [aggregate outputs](output.json) matched. Source SHA-256 `fc721b0077728d5bae762f94579556f91e65ce34ba4f89d97321a3a723356fe8`, output `7200a9a81774f95c00d8038569d7b568956502131478ed787aa3e6ed647509ba`. No 2020/21 MONITOR scoring or 2022–26 reserve data.
