# D1-329 FACTORPHRASE — huit fragments factorisés ne battent pas TWIN

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/factorphrase_d1.py) · [Agrégats](metrics.json) · [Pilote H1](../20261207_s3r_exotic_factortoken/REPORT.md)

| Découpage | Attributs seuls | Liaisons réelles | Liaisons témoin |
|---|---:|---:|---:|
| Fixe | 52,690 % | 52,012 % | 52,427 % |
| Adaptatif | 52,292 % | 52,097 % | 53,157 % |

**TWIN 54,521 %**, 1 826 origines, 1 706 ajustées. Avec liaisons adaptatives : −2,424 points face à TWIN (IC95 mensuel [−4,742 ; −0,066]), −1,060 point face au témoin à liaisons permutées (IC [−1,911 ; −0,257]), 189 décisions réparées et 232 dégradées. Perte logarithmique : 0,997708 bit/origine contre 0,993464 pour TWIN, Brier 0,249176 contre 0,247736. La syntaxe testée n'apporte rien de confirmé aux attributs seuls. Cela n'écarte pas toutes les règles factorisées.

Les huit fragments couvrent 21,22 heures contre 24 en fixe, pas un contrôle de durée appariée. Le témoin de syntaxe conserve les champs par position et change seulement les liaisons. L'âge du fragment ouvert est observable ; après un trou, le mot n'est plus complet. Pas de nouvelle comparaison de prochaine lettre ni de mesure des bits du dictionnaire. Bitstamp 2017–21, embargo 20 jours, minimum 90 TRAIN, deux répétitions exactes et 2 000 rééchantillonnages mensuels (seed 20261207), réserve fermée. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/factorphrase_d1.py daily329/a`. Pas de retuning sur le lot.
