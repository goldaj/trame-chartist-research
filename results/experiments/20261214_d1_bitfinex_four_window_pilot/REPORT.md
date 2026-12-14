# Bitfinex J+1 : 62,77 % sur 43 jours complets, 54,67 % avec repli global

Chaque jour de ce pilote contient quatre fenêtres de douze minutes, pas 24 h de marché. Quorum de trois signes égaux, règle et horloge figées avant lecture des cibles.

| Lot | Jours | TWIN | Premier passage | Solde terminal |
|---|---:|---:|---:|---:|
| Qualification 2019 | 21 | 55,56 % | 70,83 % | 59,72 % |
| 2020 | 16 | 50,00 % | 68,75 % | 50,00 % |
| 2021 | 27 | 59,62 % | 59,07 % | 63,19 % |
| 2020–21 | 43 | 55,95 % | 62,77 % | 58,23 % |

Sur 2020–21, premier passage répare **7** cas et en abîme **4** ; delta +6,82 points, IC95 % par semaines **[−7,89 ; +22,04]**. Il émet sur 24 jours contre 18 pour le solde. Sur les **11 jours où les deux émettent**, en gardant TWIN ailleurs sur la cohorte, les deux bras font **60,50 %** : les seuls désaccords opposés sont au nombre de deux, un gagné de chaque côté. Le signe du gain apparent change entre 2020 et 2021. Une partie de l’écart brut relève de la couverture, pas d’une meilleure décision aux mêmes dates.

Sur les **1 826 jours** avec TWIN partout hors des jours admissibles 2020–21, premier passage **54,673 %**, solde **54,571 %**, TWIN **54,521 %**. Le résultat local est exploratoire et ne valide pas 60 %. Ne pas ajuster de seuil ou retourner la direction après coup. Pour juger la piste, il faut du débit et beaucoup plus de dates indépendantes ; conserver ce pilote tel quel. L’horodatage de marché n’atteste toujours pas la réception. Réserve fermée.

Rejouer avec le [code du pilote H+1](../20261214_h1_bitfinex_first_passage_pilot/h1_bitfinex_first_passage_pilot.py) et la [primitive de franchissement](../20261214_valid_bitfinex_tied_first_passage/valid_bitfinex_tied_first_passage.py) placés à côté du [script](d1_bitfinex_four_window_pilot.py), sur l’archive contrôlée privée et le fichier de référence épinglé. [Protocole](PROTOCOL.md) · [Mesures](metrics.json).