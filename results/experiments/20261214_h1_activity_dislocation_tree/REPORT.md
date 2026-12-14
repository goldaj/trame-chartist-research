# H+1 : le désalignement du nombre et du volume ne bat pas CUT

| TRAIN → lot | Cas | CUT | Ensembles disjoints | Rotation volume | Ensembles non disjoints |
|---|---:|---:|---:|---:|---:|
| 2017–19 → 2020 | 8 760 | 56,819 % | 51,442 % | 50,877 % | 51,159 % |
| 2017–19 → 2021 | 8 759 | 53,813 % | 51,369 % | 50,363 % | 51,674 % |
| 2020 → 2021 | 8 759 | 53,813 % | 50,687 % | 51,416 % | 51,337 % |

En 2021, TRAIN long, il renverse CUT sur 3 209 heures où l'écart de CUT au seuil dépasse 1,98 point. Suivre tous ces désaccords répare 1 508 erreurs mais en ajoute 1 701. L’arbre ne cible donc pas assez bien les erreurs ; ses bras simplifiés ne battent pas non plus CUT. Les trois résultats sont inférieurs en Brier, dont les probabilités équilibrées d’un arbre sont ici une mesure descriptive et non une calibration attestée. Le test ne suit ni des ordres individuels ni des sens d'exécution. Repli CUT si source manquante, bootstrap par mois seed 42, pas de réserve. Rejeu `python check.py <archive Kraken XBT/USD H1 pré-2022> <sorties gelées CUT>`.