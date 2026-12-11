# GRAM · Deux relations croisées peuvent être nécessaires sans lever une ancienne ambiguïté

Chaque lettre a deux bits : signe et force relative. La signature de base contient extrémités, histogramme joint et tables des transitions dans chacun des deux bits. Ajouter le nombre de transitions signe→force d'une observation à la suivante, au sens temporel, et réciproquement. Les autres cases de chacune des quatre tables binaires se déduisent de leur case 11, des marges et des extrémités. Énumérer tous les mots de même longueur compatibles, non les observations postérieures.

## Résultat

- **Zéro résolution d'une ambiguïté conjointe ancienne** sur 65 536 suites. Si deux anciens mots partagent signature et dernière lettre, leur ajouter la même lettre crée exactement les mêmes transitions supplémentaires et la même nouvelle extrémité. Ils restent distincts : l'extension injecte toute l'ancienne classe dans la nouvelle. La taille ne peut jamais baisser.
- Règle alternative préspécifiée sur synthétique : fermer au premier préfixe où la signature conjointe est encore unique mais où **chacune des deux relations est devenue nécessaire** (les deux ablations ont >1 mot possible). 8 864 fermetures (13,53 %), 2 560 à cinq, 3 456 à six, 2 240 à sept, 608 à huit.
- Exemple 00000131 : 25 mots sous contrôle de base, 9 avec seulement signe→force et 5 avec seulement force→signe, **un seul** avec les deux. Les mots 03100001 et 01300001 survivent respectivement à une des deux ablations. Avant l'ajout, les classes avaient 5/5/1/1 mots : le passage signale une perte d'information dans les ablations, pas une extraction magique d'information de la classe complète.

## Rejeu prévu

Garder l'alternative distincte et ne jamais tester une résolution d'ambiguïté impossible. Témoin : nécessité d'une seule direction, unique sans demande de nécessité, durée/masque, renversement de la fenêtre et histogramme. Variantes de contexte taille égale, minimum 40 fermetures TRAIN, aucune donnée future. Deux replays identiques et aucun score BTC.

[Code](../../../research/trame_parallel/gram_cross_lag_joint_reconstruction.py) · [Métriques](metrics.json).
