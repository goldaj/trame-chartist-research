# GRAM · Couper quand l'ordre deviendrait ambigu

Un token peut retenir le premier et le dernier symbole ainsi que les nombres de transitions. Par exemple, `0102` est le seul mot compatible avec ses transitions, même si le symbole 0 a deux successeurs possibles. Ajouter le dernier 0 donne `01020`, désormais indiscernable de `02010`. En lisant ce dernier 0, on peut émettre `0102` et commencer le token suivant avec le 0 en mémoire, sans modifier ce qui a déjà été émis.

| Sur 6 561 mots synthétiques | Tokens | Longueur moyenne | Mots redécodés à l'identique |
|---|---:|---:|---:|
| Longueur fixe de six puis reste, sans rang | 13 122 | 4,00 | 3 726 |
| Couper au premier symbole ayant deux successeurs | 18 234 | 2,88 | 6 561 |
| Couper au premier ordre ambigu | 13 842 | 3,79 | 6 561 |
| Autoriser deux ordres, rang sur un bit | 13 122 | 4,00 | 6 561 |

La frontière d'ambiguïté économise **24,1 % de tokens** par rapport au témoin à deux successeurs, à décodage exact identique. La variante arrivée à la même longueur que la coupe fixe met un bit de rang sur **4 122/13 122** tokens et décale 2 322 émissions d'une lecture. Sans le rang, le contrôle fixe a 4 698 tokens ambigus ; en choisissant la première reconstruction lexicographique, il retrouve certains mots par coïncidence. L'instant à fournir au prédicteur est celui de l'**émission**, pas la fin de la tranche passée.

L'énumération indépendante des chemins à partir des arêtes donne la même liste d'ordres, et relire chaque préfixe retrouve exactement l'historique déjà émis. Ces résultats montrent une différence de segmentation et de fidélité, **pas** un gain en bits : deux extrémités, neuf compteurs, le rang éventuel et le codage des marqueurs ont un coût. Les grands alphabets peuvent vite rendre l'énumération coûteuse ; commencer avec vocabulaire court et rendre la latence explicite. Aucun modèle de marché testé, aucune réserve. Rejeu `python check.py`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).