# H+1 — l’ordre des désaccords inter-places ne bat pas CUT

25 959 heures 2019–21, 157 blocs hebdomadaires, même cible BTC/USD Bitstamp. Les états viennent du différentiel de rendements Binance BTC/USDT − Bitstamp BTC/USD, avec zone neutre ±1 bp et dernière clôture admise une heure avant la décision. Ce n’est ni une mesure pure de liquidité ni un arbitrage isolé de l’effet USDT.

| Bras | BA | Brier | Réparées / ajoutées vs CUT |
|---|---:|---:|---:|
| CUT | 55,926 % | 0,245253 | — |
| Fréquences, moyenne et médiane | 55,868 % | 0,245259 | 35 / 49 |
| Tresse chronologique | 55,860 % | 0,245257 | 91 / 108 |
| Tresse permutée | 55,889 % | 0,245240 | 146 / 155 |

La tresse perd **0,065 point** face à CUT (IC95 apparié **[−0,175 ; +0,048] pt**), **0,008** face au sac d’états (IC **[−0,108 ; +0,096] pt**) et **0,028** face au témoin permuté (**[−0,164 ; +0,113] pt**). Les retours et inversions donnent beaucoup plus de bascules que le simple histogramme, sans meilleure correction. Le seul petit progrès de Brier est celui du témoin permuté ; aucune preuve de la valeur de l’ordre. Le contexte exploratoire est réutilisé : aucun résultat confirmatoire.

Protocole avant score `2987bfe`, code `74dbf05`. Fixture même histogramme et ordre distinct, mutation du futur, même cible horaire, archives épinglées et double relecture bit à bit. Rejouer depuis la racine des caches `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD python /chemin/vers/check.py`. [Programme](check.py) · [Agrégats et SHA](metrics.json). Réserve fermée.