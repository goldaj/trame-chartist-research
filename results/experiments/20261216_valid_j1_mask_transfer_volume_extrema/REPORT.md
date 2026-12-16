# VALID — À J+1, le triplet de votes ne contient pas assez d’information pour choisir

Sur **365** cibles de 2021, la table de choix a été calculée sur les **366** étiquettes déjà closes de 2020, puis figée. L’accès à l’étiquette du jour n’est jamais utilisé dans le sélecteur. Les deux experts, leurs seuils et TWIN sont exactement ceux du [menu préexistant](../20261216_valid_j1_volume_extrema_overlap/REPORT.md).

| Résultat sur 2021 | BA |
|---|---:|
| TWIN | 55,698 % |
| Table réelle, apprise en 2020 | 53,396 % |
| Table équivalente, experts tournés | 55,695 % |
| Moyenne des trois probabilités réelles | 52,313 % |
| Oracle rétrospectif, une règle par triplet | 56,645 % |
| Oracle rétrospectif libre de changer par origine | 65,712 % |

La table a appris une seule dérogation à TWIN : choisir l’expert d’extrêmes quand les deux experts disent hausse mais TWIN non-hausse. Elle s’applique 16 fois en 2021, dont 4 corrections et 12 dégradations (écart −2,301 points à TWIN, [−4,649 ; −0,279]). 47 jours tombent sur deux triplets ayant moins de huit exemples étiquetés en 2020. La baisse apparaît aussi en Brier (0,250775 contre 0,249911).

Le résultat clef : **même avec les réponses**, donner un seul choix fixe à chaque triplet plafonne à 56,645 % sur ce menu et ce lot. Améliorer seulement l’apprentissage de la table ne peut pas faire apparaître 60 % ici ; il faudrait une information qui sépare des origines donnant le même triplet, ou un autre menu. Le 65,712 % est l’enveloppe sans contrainte de représentation, pas une prévision. Il ne justifie pas d’élargir le menu sans contrôle. Comparaison exploratoire ; la réserve reste fermée.

Rejeu `python check.py pressure.py volume.py parent.py loader.py`, mutation complète des réponses 2021 sans modification de la table, empreintes et repères communs vérifiés. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
