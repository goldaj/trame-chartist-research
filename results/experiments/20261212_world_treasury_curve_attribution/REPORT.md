# Pentification : le 10 ans seul ne décrit pas les deux bouts de la courbe

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Deux [feeds Treasury](https://home.treasury.gov/treasury-daily-interest-rate-xml-feed) vérifiés sur **251 séances communes** 2021 aux trois maturités ; 249 transitions après retrait de la traversée du changement de méthode. « Signe différent » inclut zéro face à hausse ou baisse ; « opposition » suppose les deux non nuls. Variation de pente en pb.

| Courbe | Médiane des pentes 5→10 / 10→30 | Signe différent entre segments (dont opposition) | Différence de signe vs variation du point 10 ans, 5→10 / 10→30 |
|---|---:|---:|---:|
| Nominale | +58 / +64 pb | 124/249 (42) | 105 / 161 |
| Réelle TIPS | +73 / +72 pb | 117/249 (52) | 125 / 169 |
| Compensation de marché | −17 / −11 pb | 159/249 (70) | 155 / 198 |

La direction de la pente nominale diffère de celle de la pente réelle dans **95** transitions sur le segment 5→10 (26 oppositions) et **93** sur 10→30 (19 oppositions). La direction d'une même pente réelle et de la compensation diverge dans 202 et 198 transitions (135 et 129 oppositions). C'est notamment dû à leur relation algébrique : **variation de pente nominale = variation de pente réelle + variation de pente de compensation** dans chaque séance. Ces trois représentations ne sont pas trois sources indépendantes. Les variations médianes absolues ne valent que de **1 à 2 pb** selon le bras ; le nombre de variations nulles va de **41 à 71**, d'où l'intérêt des comparaisons strictes et des contrôles de méthodes pour les petits mouvements.

Le test donne un motif différent du niveau du 10 ans, sans démontrer de prévisibilité. Une grammaire qui teste encore les taux peut coder séparément les deux segments, avec le niveau 10 ans et l'âge comme témoins ; ne pas assimiler ces différences de rendements par à des forwards ni à l'inflation d'enquête. Rejeu `python check.py DOSSIER_XML` avec les [mêmes deux fichiers](../20261212_world_spf_nominal_tips_decomp/REPORT.md), empreintes contrôlées. Ni score BTC ni réserve.