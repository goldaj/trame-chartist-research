# VALID — Le filtre apparié des deux excursions exclut les 60 % même avec toutes les réponses
Même TWIN, mêmes cibles que le pilote parent, sans apprendre de nouveau modèle. L’oracle corrige toutes les erreurs TWIN parmi les dates où le token existe et ne crée jamais de nouvelle erreur.

| Support | Cibles et plafond oracle 2020 | Cibles et plafond oracle 2021 |
|---|---:|---:|
| Original | 17 ; 59,535 % | 47 ; 60,311 % |
| Inversion des incréments | 36 ; 60,891 % | 45 ; 59,509 % |
| Intersection des deux | 5 ; 57,857 % | 15 ; 55,965 % |

Le filtre commun est trop étroit : même si chacune de ses dates était une erreur de la classe la plus rare, il plafonnerait à **58,265 % et 59,911 %**. Le support original seul manque 60 % en 2020 même avec les réponses. Les deux franchissements isolés de 60 % s’échangent entre original et témoin d’une année à l’autre ; comme les supports et les extrêmes diffèrent, cela ne démontre ni l’apport du rythme ni un pouvoir prédictif.

Suite scientifique : vérifier d’abord que le support d’un token peut atteindre l’objectif sur plusieurs lots, sans apprendre sur les réponses de l’oracle. Aucun nouveau backtest causal. Réserve fermée. Rejeu un fil sous verrou VALID : `PYTHONPATH=. python check.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Parent J+1](../20261215_d1_two_closed_excursion_rhythm/REPORT.md).
