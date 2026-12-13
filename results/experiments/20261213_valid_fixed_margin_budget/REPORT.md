# VALID — parfois il manque le vote, pas seulement le sélecteur

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

Sur 25 391 origines H+1 avant 2017, CUT local 57,580 %. Le plafond « libre » donne au sélecteur un vote opposé fictif sur toutes les erreurs éligibles ; le plafond du menu limite cette fiction aux désaccords réellement disponibles avec RANGS. Aucun des deux ne mesure une performance réalisable en temps réel.

| Porte figée | Éligibles / désaccords | Réel | Plafond du menu | Plafond libre |
|---|---:|---:|---:|---:|
| CUT à ≤ 1 point | 2 649 / 1 242 | 57,302 % | 59,887 % | 62,708 % |
| RANGS à ≥ 2 points | 18 867 / 2 413 | 56,727 % | 61,905 % | 88,730 % |
| Intersection | 1 573 / 718 | 57,358 % | 58,882 % | 60,619 % |

Sur ce seul lot interne, deux portes ont en théorie assez de zones d'erreur, mais pas assez de **votes opposés disponibles** : aucun meilleur sélecteur au sein du même menu ne suffit à 60 %. La porte RANGS fort dispose de ces votes, mais le routage réel se dégrade ; ce n'est pas une piste à promouvoir. Ce test n'exclut ni un nouveau signal complémentaire, ni un autre menu, ni d'autres années. Deux replays exacts. Aucun ajustement, réserve fermée.