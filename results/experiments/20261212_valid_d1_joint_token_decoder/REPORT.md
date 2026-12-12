# J+1 : lire le sens du meilleur token coûte 2,30 points

[Protocole](PROTOCOL.md) · [Code](check.py). **1 826 origines / 60 mois UTC**, mêmes champs TWIN, même Ridge, mêmes plis et embargo. Quatre probabilités codent conjointement sens et amplitude ≥100 pb. **On compare deux manières de lire exactement les mêmes sorties, pas deux ensembles de données.**

| Décodeur | BA du sens | Changements vs TWIN | Corrections / nouvelles erreurs |
|---|---:|---:|---:|
| TWIN binaire | 54,521 % | — | — |
| Additionner les probabilités des tokens haussiers puis appliquer le prior TRAIN | **54,521 %** | 0 | 0 / 0 |
| Prendre le sens du token joint modal pondéré par le prior du signe | **52,221 %** | 483 | 237 / 246 |

Écart mode joint − marginal **−2,299 points**, IC apparié mensuel 95 % **[−4,390 ; −0,221]**. La somme brute des deux têtes hausse reproduit la probabilité brute binaire (linéarité du Ridge à même matrice et pénalité), écart maximal des vérifications **8,88×10⁻¹⁶**. Aucune projection de valeurs hors [0,1] et aucune égalité de maxima entre signes n'intervient dans ce lot. Les deux règles diffèrent donc à cause du décodage, pas d'une révision des probabilités, et les corrections/dommages ne pèsent pas tous autant sur la BA.

Conséquence pour les grammaires riches : **calculer le sens à partir de la somme des probabilités, pas du token gagnant**. Cette correction conserve TWIN, elle ne découvre pas un gain nouveau ; une autre tête ou une autre factorisation doit améliorer les probabilités marginales pour battre la référence. Démonstration marché du piège [repéré en fixture](../20261212_gram_joint_token_marginal_direction/REPORT.md), sans réserve ni données individuelles.

Rejeu avec le [lecteur](../20261212_valid_twin_reference_replay/check.py) renommé `twin_input.py`, cache BTC épinglé, un fil CPU, `python check.py`.