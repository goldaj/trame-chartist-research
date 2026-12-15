# VALID — Il faut environ 1 000 bascules à l'oracle horaire de deux experts
Sur les mêmes prévisions gelées, **64 changements ne suffisent pas à atteindre 60 %, même avec les réponses**. Le résultat ressemble aux témoins où l'ordre des succès est aléatoire : aucune indication répliquée de longues fenêtres où le même expert serait le bon.
| Année | Heures | CUT fixe | Oracle à 8 bascules | Oracle à 64 bascules | Permutations à 64, médiane [5–95 %] | Oracle libre | Bascules min. pour le plafond |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2020 | 8 760 | 56,82 % | 57,64 % | 59,62 % | 59,64 % [59,45–59,86] | 67,29 % | 1 003 |
| 2021 | 8 759 | 53,81 % | 54,70 % | 56,86 % | 56,96 % [56,76–57,17] | 63,81 % | 937 |

Les 1 003 et 937 changements ne sont pas ceux nécessaires pour atteindre 60 %, mais ceux nécessaires pour capter **tout** le potentiel de ce menu. Sur 2 028 puis 1 828 désaccords, l'expert gagnant change environ une fois sur deux. Un petit excès à 2/4/8 changements en 2020 ne se reproduit pas en 2021. Le témoin préserve années, classes et emplacements de désaccords, mais pas toute la dépendance temporelle des résultats ; les bandes sur 32 permutations sont descriptives.

L'oracle est un plafond rétrospectif, pas le score d'un routeur. Le prochain sélecteur causal reste libre de changer à **chaque heure** : on ne lui impose pas la limite de 64. Résultat de ce menu uniquement, distinct de l'oracle large multi-experts. Aucune réserve consultée. Le code vérifie les empreintes des prévisions, l'alignement UTC, le résultat à budget zéro et compare le calcul exact à une énumération exhaustive sur 32 trajectoires synthétiques.

Rejeu : `python check.py <racine des archives de prévisions>`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).