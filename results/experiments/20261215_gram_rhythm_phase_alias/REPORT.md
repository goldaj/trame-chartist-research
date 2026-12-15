# GRAM · Un témoin décalé de six heures peut être exactement le même token

La [phase rythmique testée à J+1](../20261215_d1_balanced_pulse_phase/REPORT.md) tourne sur la période du motif, pas forcément sur 24 heures. Si cette période divise le décalage, le témoin est identique. Même en dehors de ce cas, plusieurs façons d'aligner le motif peuvent produire un ensemble de phases inchangé. Enfin, la moyenne circulaire peut effacer une différence encore présente dans cet ensemble.

| Sur 6 400 mots synthétiques de 24 pas | Décalage 1 | Décalage 6 |
|---|---:|---:|
| Même phase car le décalage est multiple de la période | 512 | 1 792 |
| Période non triviale mais ensemble optimal inchangé | 103 | 127 |
| Ensemble changé mais premier moment identique | 181 | 5 |
| Premier moment effectivement modifié | **5 604** | **4 476** |

Ajouter les deux moments suivants récupère 177 des 181 changements masqués à un pas et 5 sur 5 à six pas, mais ne résout pas une vraie symétrie du motif. Sur 4 096 mots de 12 pas exhaustifs, le décalage de six est neutre dans la moitié des cas, intégralement par période. Pour un prochain test, annoncer trois chiffres : dates avec phase calculée, dates où le témoin déplace réellement la phase, et décisions modifiées. Un témoin par rotation doit être évalué notamment sur le support où il change effectivement la représentation ; ne pas ranger les copies identiques parmi les contrôles distincts.

Les 24 pas sont échantillonnés à densités égales (256 brassages par nombre d'impulsions) : **30,1 %** de rotations à six pas n'y modifient pas le premier moment, sans implication sur la fréquence BTC. Covariance exacte des ensembles de phases et conservation de la distance vérifiées ; précision numérique des moments contrôlée. Pas de nouveau marché ni score, aucune réserve. Rejeu `node check.mjs`. [Protocole](PROTOCOL.md) · [Détails](metrics.json).