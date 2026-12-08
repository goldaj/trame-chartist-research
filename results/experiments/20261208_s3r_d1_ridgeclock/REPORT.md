# D1-628 RIDGECLOCK — avance ou retard des pics de volume

**Pas de gain.** Dans des blocs de quatre heures, tester si le pic de volume arrive tôt ou tard et relier le changement de rythme aux corps et mèches donne 52,792 % sur les mêmes jours. TWIN est à 54,521 % et l'horloge de volume lue dans l'autre sens fait mieux que la version réelle à titre descriptif.

| Variante | Équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 / 0 |
| Marges seules | 53,359 % | 0,248129 | 77 / 98 |
| Chronologie renversée | 53,682 % | 0,248257 | 91 / 106 |
| Sans tempo précédent | 52,919 % | 0,248367 | 83 / 111 |
| Transitions de tempo | 52,792 % | 0,248163 | 82 / 112 |

1 826 origines communes, 1 706 ajustées, 1 545 avec changement du tempo. Delta vs TWIN −1,729 point, IC mensuel 95 % [−3,164 ; −0,340] ; vs ordre inversé −0,890 [−1,964 ; +0,239]. Les ex aequo prennent la première position. Le témoin sans tempo précédent emploie la position opposée du tempo courant dans le calcul ; il ne possède aucune histoire ordonnée de tempo. Le volume est normalisé par bloc ; ces pics ne montrent pas qui négocie ni quand ont lieu les transactions à l'intérieur d'une heure.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/ridgeclock_d1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.ridgeclock_d1 sortie`. Vérifié : ex aequo et volume nul, invariance à l'échelle et au futur. Deux replays exacts (0,68 et 0,64 s), JSON et prédictions privées. Aucune réserve 2022–26, aucun ordre, aucun PnL.