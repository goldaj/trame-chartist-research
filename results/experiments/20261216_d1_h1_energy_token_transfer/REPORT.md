# J+1 — Le champ qui aide l’amplitude horaire ne se transfère pas au jour suivant
Transfert du même token de concentration des 24 dernières variations horaires réellement antérieures à l’origine, entraîné sur **365 jours 2017**, appliqué aux **729 / 730 jours** des deux lots 2018–19 / 2020–21. Cible : amplitude clôture UTC à clôture UTC du prochain jour, et non son signe.

| Apprentissage après le score | Brier ordinal 2018–19 / 2020–21 | Exact 2018–19 / 2020–21 |
|---|---:|---:|
| Ratio des 24 h seul | **0,200449 / 0,199098** | 32,51 % / 32,05 % |
| + concentration récente | 0,202129 / 0,201837 | 29,08 % / 28,08 % |
| + concentration décalée de 24 h | 0,201560 / 0,201298 | 33,88 % / 29,32 % |

Le Brier est plus mauvais avec la concentration récente sur les deux lots temporels et dans les deux modes d’apprentissage ; intervalles de l'effet en ligne incluant zéro. Le ratio simple bénéficie de la mise à jour par rapport à sa propre version figée. La meilleure valeur de l’exact sur le premier lot pour le retard ne se reproduit pas sur le second. **Pas de transfert démontré de H+1 vers J+1**, ni d'amélioration directionnelle puisque TWIN n'est pas modifié. Contrôle UTC passé, réserve fermée.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
