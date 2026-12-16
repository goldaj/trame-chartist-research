# VALID — Une différence de probabilité ne résout pas les désaccords J+1

Le triplet de votes TWIN/extrêmes/volume a été testé [seul](../20261216_valid_j1_mask_transfer_volume_extrema/REPORT.md), puis avec un bit de plus sur le même support. Le seuil de distance **0,03114** est la médiane des 115 désaccords de 2020, fixé avant la lecture des réponses de 2021. Le témoin ajoute plutôt un bit de week-end à l’origine en UTC.

| Information du sélecteur | Prévision 2021 | Oracle 2021 par cellule | Cas avec moins de huit exemples d'amorce |
|---|---:|---:|---:|
| Triplet seul | 53,396 % | 56,645 % | 47 |
| Triplet et distance de probabilités | 53,450 % | 56,645 % | 62 |
| Triplet et état week-end | 53,491 % | 56,713 % | 50 |
| TWIN | **55,698 %** | — | — |

L’écart de scores ne relève pas le plafond même avec les réponses. L’ajouter fait monter le repli pour faible support de 47 à 62 jours, et le sélecteur conserve quatre corrections pour douze dégradations. L’IC apparié du gain contre TWIN est [-4,480 ; -0,040] points. Le résultat ne signifie pas que les probabilités ne contiennent jamais d’information : il montre que **ce bit de séparation précis** échoue pour ce menu, même au plafond rétrospectif. La prochaine information doit être réellement différente des trois scores, par exemple un état de flux disponible indépendamment, plutôt qu’une autre subdivision à faible couverture.

365 cibles 2021 appariées, mêmes probabilités natives et seuils ; contrôle de mutation intégrale des réponses 2021, empreintes des scripts gelés et seuil de décision maintenu. Rejeu CPU un fil : `python check.py pressure.py volume.py parent.py loader.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
