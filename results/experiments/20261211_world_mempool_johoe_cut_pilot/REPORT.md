# Premier pilote mempool H+1 : pas de gain sur les deux semaines

280 heures TRAIN (2017–2018) et 280 de comparaison (2019 et 2021), exactement appariées à CUT, mêmes labels et aucune réserve.

| Bras | Total | 2019 | 2021 | Corrections/dégradations |
|---|---:|---:|---:|---:|
| age | 58,571 % | 61,747 % | 55,583 % | 18/17 |
| base | 58,214 % | 61,523 % | 55,001 % | 0/0 |
| composition | 57,143 % | 63,840 % | 50,367 % | 24/27 |
| delayed | 57,143 % | 62,411 % | 51,898 % | 19/22 |
| size | 57,143 % | 63,135 % | 51,092 % | 24/27 |

La composition donne **+2,32 points** bruts en 2019 mais **−4,63 points** en 2021 ; le résultat cumulé égale le bras taille seule et la composition retardée, et leur Brier reste moins bon que CUT. Le témoin âge donne un seul cas net et son Brier se dégrade. Aucun gain du mempool établi sur ce pilote, ni seuil 60 % atteint sur son support cumulé. La performance CUT sur ces deux semaines n’est **pas** son benchmark complet.

Journal : `check.py` convertissait la cible en entier avant une opération bit à bit demandant un booléen et omettait l'origine de minuit en fin de fenêtre dans les lignes par semaine. `check_v2.py` corrige ces deux erreurs de mesure sans modifier le modèle ni les prédictions ; deux replays de la version corrigée sont identiques. Une stratification plus large est nécessaire avant de conclure à l’absence de signal.
