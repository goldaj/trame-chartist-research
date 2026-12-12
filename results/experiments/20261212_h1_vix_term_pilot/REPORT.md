# H+1 : la pente VIX n’améliore pas la correction de CUT

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Archives et horloges](../20261212_world_vix_term_causal_grid/REPORT.md). Sur le même support et les mêmes horloges, **194 dates d'entraînement** (4 656 fenêtres H1) et **787 dates de suivi** (18 884 fenêtres H1). Lecture des valeurs Cboe à minuit UTC avec expiration après 24 h, pas de réutilisation d'une séance fermée. Corriger sur les cellules apprises et revenir à CUT ailleurs.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées |
|---|---:|---:|---:|
| CUT | **56,221 %** | **0,244873** | – |
| Calibration sans bloc VIX | 54,863 % | 0,246719 | 2 287 / 2 451 |
| Signe de pente frais | 55,121 % | 0,246332 | 1 820 / 1 954 |
| Signe de pente retardé | 55,265 % | 0,246277 | 1 829 / 1 936 |
| Variation du 9 jours seule | 54,826 % | 0,246557 | 2 098 / 2 276 |

Effet du signe frais contre CUT **−1,099 point**, IC apparié par mois **[−1,645 ; −0,531]**. Avec repli hors couverture : 55,168 % contre 55,714 % CUT. Deux cellules seulement passent le seuil dans chaque bras de pente ; ne pas conclure de cet essai que les périodes d'inversion rare ne contiennent rien. L'horloge retardée demeure un témoin, pas un choix de modèle. Aucune réserve ouverte ; retourner les labels du suivi n'altère aucune prévision.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_h1_vix_term_pilot/check.py PRÉFIXE_CBOE`. Valeurs source et résultats par cas non publiés.