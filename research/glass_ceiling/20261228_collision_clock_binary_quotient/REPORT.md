# Collision de transitions : le nombre distinct quantifié est un alias exact de la durée

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 256 mots binaires et 6 561 ternaires de longueur 8, 20 707 identités vérifiées. Pour un même préfixe, une paire dirigée répétée implique sa version non orientée et son sommet d'arrivée répétés. La première fermeture DIRECTED ne peut donc précéder les deux autres, pour la même frontière initiale. En binaire, quatre paires possibles impliquent fermeture au plus à longueur 6. Les comptages dépendent des mots synthétiques, pas du marché.

**Précision importante au rapport précédent :** si la première collision déclenche, le compte distinct est n−2. Au cap8 sans collision, il vaut n−1=7 alors que n−2=6. Les deux valeurs sont dans la même classe ≥5 du token réel. Le compte *quantifié* est donc exactement une fonction de n pour DIRECTED, en binaire comme en ternaire, même au cap ; le compte brut ne l'est pas. Retirer cette composante du token DIRECTED ne perd aucune information s'il contient déjà la durée. La masse de lissage doit toutefois être conservée pour obtenir la même loi ajustée.

| Alphabet et règle | États (durée, net, classe) | États (durée, net) | Groupes ambigus |
|---|---:|---:|---:|
| Binaire directed | 10 | 10 | 0 |
| Binaire undirected | 9 | 7 | 2 |
| Binaire vertex | 6 | 5 | 1 |
| Binaire fixed | 6 | 3 | 3 |
| Ternaire directed | 18 | 18 | 0 |
| Ternaire undirected | 23 | 18 | 5 |
| Ternaire vertex | 12 | 9 | 3 |
| Ternaire fixed | 6 | 3 | 3 |

Dans le ternaire, la durée de DIRECTED est postérieure à UNDIRECTED sur 4 212/6 561 mots et à VERTEX sur 5 184/6 561 ; UNDIRECTED et VERTEX sont incomparables (2 916 dans un sens et 1 458 dans l'autre). Par exemple [0,−1,−1,−1] et [−1,0,−1,−1]. Les autres règles ne partagent pas l'alias de classe : en ternaire, UNDIRECTED a cinq groupes ambigus et VERTEX trois. On ne déduit pas de ces relations locales une relation globale de nombre de segments pour un flux dont les frontières divergent. Pas de nouveau backtest, pas de performance ni ouverture de réserve.
