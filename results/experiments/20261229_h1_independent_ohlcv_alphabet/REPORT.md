# H+1 · Les alphabets OHLCV couvrent des erreurs inédites, le tri reste absent

[Protocole avant score](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 18 prédictifs, 6 diagnostics oracle, 2 rejeux CPU identiques, 16 SHA, 9 fixtures et 364 préfixes. 4 215 origines TRAIN et 4 416 inutilisées ; deux fenêtres de 1 335 TEST, avant 2022. Les données individuelles restent locales. BA %.

| Fenêtre | LAST | COUNT | RANGE | VOLUME | LOC | RV | RLOC | COMB | ROT | Oracle COUNT | Oracle OHLCV | Oracle union | Corrections inédites |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 54,954 | 55,268 | 50,995 | 50,705 | 55,053 | 50,118 | 55,701 | 54,358 | 47,663 | 55,268 | 92,454 | 92,454 | 494/603 |
| 2019NovDec | 57,019 | 57,022 | 49,349 | 46,835 | 57,863 | 47,479 | 56,775 | 56,231 | 52,736 | 57,096 | 92,100 | 92,100 | 466/574 |

Les cinq alphabets apportent **494 et 466 réparations inédites** par rapport au couple LAST+COUNT (603 et 574 erreurs de LAST). Oracle union 92,454 % et 92,100 %, minimum hors un jour 92,291 % et 91,927 %. Ces valeurs supposent connaître la vraie direction : ni backtest de routeur ni garantie de gain. RLOC a un gain brut de 0,747 pp sur le premier pli mais borne −1,562 ; LOC 57,863 % sur le second contre LAST57,019 %, borne −0,882, 166R159D. COMB reste inférieur dans les deux fenêtres. RANGE/VOLUME sont faibles, mais apportent des erreurs différentes ; elles ne sont pas prouvées statistiquement indépendantes. Le contrôle ROT est inférieur mais le gain contre LAST n'est pas établi. Aucun candidat promu ni 60 % confirmé. La comparaison CUT 55,308 % reste descriptive (autres origines). 

Rejouer `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py DOSSIER_2018S1 DOSSIER_2018T3 DOSSIER_2018T4 DOSSIER_2019`. Réserve fermée.
