# Cascade H+1 → J+1 : +1,049 point exploratoire, sans dépasser le témoin haut

Comparer les anciennes prévisions horaires déjà émises à TWIN avant de choisir s’il faut le suivre ou prendre le verdict opposé d’un des huit experts. 170 désaccords TRAIN au premier semestre, **165 désaccords admissibles sur 178 origines** du second semestre 2021. Aucun résultat horaire n’entre dans les variables, uniquement les prévisions signées et leurs écarts.

| Bras | Précision sur les 178 dates | AUROC désaccords | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 55,738 % | — | — |
| Verdict, marge et compte des experts quotidiens | 55,119 % | 0,503 | 10 / 11 |
| + part d’accord horaire seule | 55,157 % | 0,525 | 11 / 12 |
| + marge et évolution du soutien intra-journalière | **56,787 %** | 0,519 | 12 / 10 |
| Mêmes variables horaires retardées d’une semaine | 53,488 % | 0,501 | 10 / 14 |

Le meilleur bras central améliore TWIN de **+1,049 point**, mais le témoin à même nombre de changements, mois et verdict atteint **57,912 %** à son quantile 95 %, médiane 53,413 %. Deux réparations nettes ne démontrent pas un avantage stable. Cette piste vaut un nouveau test historique préspécifié à une autre date/coupure plutôt qu’un réglage sur le semestre déjà lu. Ce n’est ni 60 % ni une validation indépendante.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). Rejeu : mêmes arguments que [la ventilation du menu J+1](../20261214_valid_d1_oracle_half_class/REPORT.md), en ajoutant l’archive CUT horaire comme deuxième argument. Toutes les empreintes sont vérifiées ; aucun cas individuel ni réserve ouverte.