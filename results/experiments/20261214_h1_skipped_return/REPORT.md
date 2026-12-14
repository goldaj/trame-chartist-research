# H+1 · Le retour par saut change le token, pas le score de façon établie

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

| Fit | Test | CUT | Aire du retour par saut | Corrections / dégradations | Quantile 5 % du delta |
|---|---|---:|---:|---:|---:|
| 2017–19 | 2020, 8 760 h | 56,819 % | 56,830 % | 6 / 5 | −0,032 pt |
| 2017–19 | 2021, 8 759 h | 53,813 % | 53,836 % | 10 / 8 | −0,079 pt |
| 2020 | 2021, 8 759 h | 53,813 % | 53,836 % | 8 / 6 | −0,035 pt |

Au fit long, **3 344 / 3 168** fenêtres ferment, seulement 11 / 18 décisions changent. L’aire est strictement opposée à la clôture 1 049 / 1 394 fois. Retirer les sauts donne zéro fermeture stricte. Les contenus dernier pas et premier saut aux mêmes fronts font moins bien que CUT. Le témoin plus simple sans saut obligatoire donne **56,982 % en 2020** (q05 +0,012 pt) mais **53,654 % en 2021** contre 53,813 % : l’indice local ne se transfère pas. Les Brier de l’aire sont très proches et ne progressent pas systématiquement. Pas de nouveau seuil, pas de signal promu.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP_M1 CUT_pre2022.npz` (empreintes dans le code). Fenêtres causales closes avec garde d’une heure ; réserve fermée, rien d’individuel republié.