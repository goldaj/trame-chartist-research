# Mémoire préquentielle du conséquent du mot — J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/dbe3a638d1101c16946f18a999ae6d02b5841dc8/results/experiments/20261228_d1_word_consequent_memory/PROTOCOL.md). 60 évaluations et 14 336 vérifications exhaustives (oracle scalaire et préfixe, 1 024 séquences binaires de 10 bits). CSV historique vérifié, aucune donnée future, amorce t=68 appariée avec le test d'âge de récurrence précédent. La vraie direction à t est seulement utilisée pour la résolution de l'origine t−1 avant la nouvelle prévision. L'alphabet conjoint est calculé dans les cas avec 12 cellules par mot (l'expression de diagnostic supplémentaire `q[7]` n'est pas utilisée par le décodeur).

| Fenêtre | LAST | WORD4 | CONSEQUENT | DISJOINT | ROT | MAJ3 | AGE-CONSEQUENT | WORD-AGE-CONSEQUENT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 % | 49.590 % | 51.968 % | 49.023 % | 46.232 % | 52.117 % | 49.011 % | 50.323 % |
| 2016 | 46.932 % | 52.573 % | 44.744 % | 44.835 % | 51.053 % | 48.013 % | 48.599 % | 53.104 % |
| 2017 | 46.597 % | 49.380 % | 46.415 % | 46.970 % | 47.570 % | 51.544 % | 43.802 % | 46.952 % |
| 2018 | 44.368 % | 51.843 % | 49.862 % | 49.614 % | 48.766 % | 52.496 % | 49.392 % | 47.500 % |
| 2019 | 51.005 % | 49.992 % | 46.884 % | 44.556 % | 46.274 % | 46.851 % | 47.996 % | 50.041 % |
| 2020–21 | 57.362 % | 52.119 % | 53.077 % | 47.624 % | 54.107 % | 48.549 % | 50.645 % | 50.106 % |

Sur 2020/21, le conséquent précédent existe sur 731/731 origines, également en disjoint et rotation. Les tokens distincts sont 68/731 disjoint, 281 rotation, 171 majorité des trois, 358 retard du conséquent. CONSEQUENT 53,077 % vs LAST 57,362 %, 89 réparations/103 dommages (−14 bonnes décisions nettes), borne −7,155 points ; ROT-CONSEQUENT est meilleur à 54,107 %, MAJ3 48,549 %. LAG-SIGN est exactement LAST. WORD4 52,119 % ; l'ajout du conséquent et de l'âge 50,106 %, donc le vocabulaire plus riche ne répare pas la baisse. Dans 2015 et 2018 certains bras battent localement LAST, mais l'orientation ancienne de LAST est fragile et aucun transport ne suit. Aucun gain du souvenir du dernier conséquent ou de son vote de majorité, indépendamment de la disponibilité du token ; ne pas assimiler disponibilité et détectabilité. Réserve fermée, [agrégats](metrics.json), aucune promotion.
