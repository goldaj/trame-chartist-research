# J+1 · Le micro CME ne couvre pas assez de dates pour atteindre 60 % seul

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Horloge](../20261212_h1_cftc_micro_2021_panel/publication_dates.json). Sur les **1 826 jours** de TWIN (**54,521 %**), on remplace pour ce calcul chaque décision admissible par la vraie réponse. C'est un plafond d'oracle, pas une prévision.

| Fenêtre suivant l’activation | Jours couverts | Erreurs réparables (hausses / non-hausses) | Plafond |
|---|---:|---:|---:|
| 1 jour | 33 | 7 / 7 | 55,292 % |
| 3 jours | 99 | 29 / 16 | 56,945 % |
| 7 jours | 218 | 55 / 42 | **59,809 %** |

Même pour sept jours, 60 % exigerait **103,61 %** du gain qu'autorisent les corrections parfaites du lot. Cela ne borne pas un modèle capable de prédire hors fenêtre, ni une source équivalente mais qualifiée avant le lancement du micro. Le [pilote directionnel](../20261212_d1_cftc_micro_asof_pilot/REPORT.md) ne bat pas non plus TWIN. Aucun ajustement nouveau, aucune réserve et aucun ordre. Rejeu : `PYTHONPATH=. python results/experiments/20261212_d1_cftc_micro_coverage_ceiling/check.py results/experiments/20261212_h1_cftc_micro_2021_panel/publication_dates.json`.
