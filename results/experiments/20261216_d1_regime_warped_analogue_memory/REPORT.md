# J+1 — Déformer le tempo aide contre l’alignement fixe une année sur deux

Les six signes des blocs de quatre heures sont connus après la clôture du jour. Le score de proximité peut décaler un motif d’un bloc au maximum sans changer ses extrémités. Même côté TWIN, bibliothèque de 180 jours, au plus 16 voisins, trois comparateurs et les mêmes 366/365 cibles.

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Alignement déformable, réponses ajoutées après clôture | 55,895 % | 54,334 % |
| Même alignement, bibliothèque figée | 55,277 % | 52,506 % |
| Blocs minutés sans déformation, bibliothèque actualisée | **59,298 %** | 51,444 % |
| Récence seule, bibliothèque actualisée | 53,432 % | 51,017 % |

Les réponses récentes améliorent le candidat déformable de +0,618 puis +1,828 point face à sa version figée, descriptivement. Mais le candidat reste sous TWIN deux années de suite. À budget égal, déformer le tempo perd 3,403 points en 2020 et gagne 2,890 en 2021 face aux blocs minutés ; les intervalles mensuels appariés recouvrent zéro dans les deux lots. La forme déformable et la forme à horloge fixe ne sont pas interchangeables, mais aucun mode de sélection causal validé ne permet de capter la bonne variante au bon moment.

UTC, empreintes, motif déformé et mutation d’une réponse future vérifiés. `python check.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
