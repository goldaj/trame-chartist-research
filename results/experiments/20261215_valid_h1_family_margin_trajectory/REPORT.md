# VALID H1 : les petites variations de confiance laissent trop peu de corrections

[Protocole](PROTOCOL.md) · [rejeu](check.py) · [métriques](metrics.json) · [scripts amont](../20261215_valid_h1_cross_family_oracle/REPORT.md). Le routeur apprend sur 1 038 désaccords de 2020 puis est gelé. Sur les 8 760 heures de 2021, 1 563 origines sont admissibles ; le passé horaire/journalier est retrouvé par égalité exacte UTC, jamais par décalage d’un index à travers une lacune. CUT reste la référence à **53,81 %**.

| Variables du routeur | AUC sur occasions | Bascules | Réparées / dégradées | Score réévalué | Oracle de sa porte |
|---|---:|---:|---:|---:|---:|
| Marges présentes | 0,523 | 84 | 47 / 37 | 53,91 % | 54,34 % |
| + variation à 1 h | 0,525 | 106 | 61 / 45 | 53,98 % | 54,50 % |
| + variation à 24 h | 0,526 | 91 | 48 / 43 | 53,85 % | 54,35 % |

La variante horaire gagne **+0,17 point** sur ce lot (IC apparié mensuel [+0,05 ; +0,31]), mais l’AUC presque inchangée n’établit pas que la trajectoire classe mieux les corrections. Même la meilleure sélection avec réponses à l’intérieur de sa porte plafonne à **54,50 %**. Aucune confirmation sur une autre cohorte ; seuil de routage non resélectionné. La précision équilibrée est celle du modèle de direction, pas du token. Réserve fermée.
