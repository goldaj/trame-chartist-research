# The same three-bar token does not improve BTC or USD/JPY

Both targets were evaluated at exactly 7,084 common hourly origins
(12,871 earlier training origins), keeping eligible input hours and
target direction separate. This is a fixed grammar trial rather than a
comparison against the broader previously fitted CUT/TWIN models.

| Target | Last-sign baseline | UTC hour baseline | Three signs plus size token | Paired lift vs last sign |
|---|---:|---:|---:|---:|
| BTC | 51.923% | 51.249% | 51.666% | −0.257 pp [−1.164, +0.666] |
| USD/JPY | 50.423% | 50.185% | 49.890% | −0.533 pp [−2.024, +1.033] |

Annual token effects have opposite signs for both targets. There is no
evidence of a portable directional advantage for this grammar. The
BTC token makes slightly more repairs than harms (619/614) but does a
little worse on balanced accuracy because the two classes get equal
weight, not each hour. This does not imply USD/JPY is intrinsically
harder or that all cross-market training is unhelpful.

Reproduce with `python audit.py PRIVATE_FX_EXTRACT.gz PATH_TO_BTC_RECOVERY`.
The hourly yen extract is hashed and limited to 2017–2021. Annual BTC
minute files through 2021 reconstruct only fully observed bars. No
2022–2026 BTC data were loaded. No prices or proprietary bank arrays
are reproduced here.
