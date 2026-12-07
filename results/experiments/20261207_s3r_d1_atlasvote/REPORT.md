# D1-226 ATLASVOTE : même 22 variantes ne fournissent pas un vote directionnel utile

[Protocole](../../../research/s3r_d1/PROTOCOL_226_ATLASVOTE.md) gelé à `7811351c4031b3dccf2346db6b04b35f3fbf18c0` ; 22 profils de décision primaires distincts sur 1 826 jours 2017–21, TWIN à 54,521 %. Seuls les choix préfixés, pas le meilleur bras de chaque cycle.

| Nombre de désaccords requis | Erreurs TWIN touchées | Bonnes réponses touchées | Vote effectif | Plafond avec connaissance des réponses |
|---:|---:|---:|---:|---:|
| ≥1 | 455 | 563 | 48,182 % | 79,210 % |
| ≥2 | 275 | 347 | 50,267 % | 69,378 % |
| ≥3 | 178 | 225 | 51,809 % | 64,174 % |
| ≥5 | 84 | 115 | 52,792 % | 59,114 % |
| ≥12, majorité stricte | 2 | 8 | 54,198 % | 54,639 % |

Filtrer aux désaccords de deux bras ou plus ne permet pas 70 % dans ce lot, même rétrospectivement avec les réponses. À partir d’un seul désaccord, il faudrait corriger environ 62,7 % du **poids** équilibré des erreurs accessibles sans casser de bonnes réponses. STRATUM touche seul 60 erreurs, VOWELS 31 et MASONRY 29, mais ce sont des attributions après observation, pas des critères de sélection. Aucun plafond imposé aux futurs capteurs ni aux méthodes non limitées à ces décisions.

`python -m research.s3r_d1.atlasvote_d1_226 --out daily226` avec archives privées épinglées ; deux replays CPU identiques. Aucun fit ni export par cas ; les réserves sont intactes.
