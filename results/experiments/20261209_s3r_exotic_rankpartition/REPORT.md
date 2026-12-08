# H1-725 RANKPARTITION — les rangs discriminent mieux les heures d'un même mois
L'AUROC est la proportion de paires hausse/non-hausse correctement ordonnées (égalité = demi-point), **pas** le pourcentage d'heures dont la direction est correctement prédite.
| Sur 47 mois internes pré-2017 | AUROC intra-mois moyenne | AUROC globale | Témoin mélangé dans chaque mois |
|---|---:|---:|---:|
| Rangs | 56,900 % | 54,776 % | 49,351 % |
| Corps/mèches | 50,954 % | 50,470 % | 49,611 % |
| Corps H4 | 55,364 % | 52,862 % | 49,732 % |
| Volume H4 | 51,069 % | 50,040 % | 49,857 % |
| Moyenne des quatre bras | 57,075 % | 53,517 % | 49,373 % |
| Prévalence par pli | 50,000 % | 49,903 % | 50,000 % |
Par contraste pré-déclaré les rangs battent les corps/mèches sur 40 mois sur 47, écart +5,946 points d'AUROC intra-mois, IC 95 % par mois [4,666 ; 7,236]. Ne pas lire ce résultat sur des prévisions internes de TRAIN comme une validation indépendante ni déclarer la moyenne meilleure que les rangs. Confirme la différence entre classer les heures d'un mois et rattraper une fréquence mensuelle erronée.
[Protocole avant analyse](PROTOCOL.md) · [Code](../../../research/token_grammar/rankpartition_h1.py) · [Métriques](metrics.json). Deux reproductions identiques (0,28 s). `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/rankpartition_h1.py OUT`. Pas d'accès à MONITOR dans ce cycle ni à la réserve ; aucun prix ou vecteur publié.
