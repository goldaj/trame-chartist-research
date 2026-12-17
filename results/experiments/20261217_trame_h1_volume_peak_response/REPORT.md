# BTC H+1: response around volume peaks worsened CUT

For the completed hour, the token measured the signed difference between the five-minute move after and before its largest interior volume peak, omitting the peak minute itself. It is not a forecast made within the hour. Every one of the 17,520 monitor origins had usable volume and minute bars, as did 26,280 TRAIN origins.

| Rule added to CUT | Balanced accuracy | Paired change (pp), 95% weekly interval | Repairs / harms |
|---|---:|---:|---:|
| Unchanged CUT | 55.308% | reference | 0 / 0 |
| Align to actual volume peak | 55.002% | −0.306 [−0.558, −0.073] | 275 / 329 |
| Shift within-hour volume by seven minutes | 55.303% | −0.005 [−0.140, +0.136] | 76 / 77 |
| Align to absolute price-return peak | 55.125% | −0.183 [−0.424, +0.042] | 227 / 260 |

The aligned volume feature made nearly the same negative change in both monitor years (−0.310 and −0.304 points), despite changing many more decisions than the rotation witness. A volume-selected event at these settings does not improve the existing next-hour predictions. Do not select alternative shifts or signs on these dates. No reserve opened.

Protocol frozen at 55dc128ec9750cc1b65f59e481c3b35f73580731 before execution. Reproduce with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <directory-containing-input> <pre-2022-CUT-npz>`. 4,096 paired weekly draws, seed 16621, source bars and private CUT probabilities excluded from publication.
