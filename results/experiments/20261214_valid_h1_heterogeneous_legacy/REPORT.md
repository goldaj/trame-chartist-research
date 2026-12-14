# VALID · À H+1, CENSOR concentre les bonnes possibilités de correction, sans dire quand basculer

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

Sur **43 800 origines 2017–21**, le menu CENSOR min5 / DIEDRE / CROSSCUT / QUOTETRIAD donne **68,684 % rétro avec les réponses**, contre **67,735 %** pour la médiane des rotations conjointes (0/4 096 aussi haut). Le dépassement du témoin apparaît aussi sur les cinq années, dont 2021 (**65,372 %** contre **64,864 %**, 1,51 % des rotations atteignent le score). Ce témoin préserve les fréquences, intersections et classement mensuel par direction de CUT, mais ne rend pas les jours échangeables par construction et n’est pas une confirmation indépendante.

| Tête | Plafond seul, avec repli CUT | Réparations uniques dans le menu |
|---|---:|---:|
| CENSOR min5 | 66,995 % | 4 358 |
| DIEDRE | 56,490 % | 97 |
| CROSSCUT | 58,255 % | 538 |
| QUOTETRIAD | 55,838 % | 14 |

Sans CENSOR, le menu tombe à **58,751 %** même avec les réponses. En mode causal, vote strict à 3/4 **55,702 %** (186 bascules), n’importe quel désaccord **54,364 %** (11 951 bascules), CUT **55,714 %**. Cet audit historique montre que le désaccord lié aux cinq dernières minutes mérite d’être isolé, pas simplement ajouté à une majorité. Tester ensuite si une caractéristique des dernières minutes observables identifie les bonnes corrections à volume égal. Ne jamais présenter le plafond comme une accuracy déployable ni comme dépassement des 60 %.

Rejouer : `python check.py CUT54.npz CENSOR115.npz DIEDRE142.npz CROSSCUT171.npz QUOTETRIAD242.npz` (empreintes dans le code). Aucun accès à la réserve ni prévision unitaire publiée.