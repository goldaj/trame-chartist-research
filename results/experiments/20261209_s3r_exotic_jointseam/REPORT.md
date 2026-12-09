# H1-773 · JOINTSEAM

Dans les 16 h arrêtées à t−2 h, la rupture commune des moyennes des lettres du corps et des mèches ne prédit pas mieux que les deux moitiés fixes. La rupture choisit une coupe non centrée dans 90,99 % des fenêtres ajustables. Couverture : 43 800 origines, dont 43 056 ajustées. Rien n'est filtré du score.

| Variante | Exactitude équilibrée | Brier | Corrections / dégradations vs CUT |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 / 0 |
| Rupture jointe | 55,600 % | 0,245612 | 975 / 1 027 |
| Champs fixes | 55,600 % | 0,245617 | 604 / 655 |
| Champs fixes + longueur | 55,652 % | 0,245617 | 626 / 654 |
| Rupture du corps seul | 55,576 % | 0,245614 | 967 / 1 028 |
| Frontière réfléchie | 55,591 % | 0,245648 | 826 / 881 |

Joint–CUT : −0,115 point (IC apparié par mois 95 % [−0,291 ; +0,059] ; borne corrigée −0,320). La coupe réfléchie transforme les champs sur 90,99 % des fenêtres ajustées et change 1 221 décisions, mais aucun gain n'est établi contre elle ni contre les champs fixes. Les 8 champs de la coupe fixe servent de socle commun ; les dupliquer modifierait artificiellement la pénalité Ridge, ils ne sont donc pas répétés dans le témoin fixe. Les égalités du critère de découpe sont résolues en arithmétique entière avant application de la règle médiane.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/jointseam_h1.py) · [Métriques et empreintes](metrics.json). Au poste de recherche : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.jointseam_h1 exotic773/a`, puis même commande pour `b`. Deux lectures 1,16 s et 1,10 s de temps réel, fichiers agrégés et prédictions privées identiques. Fixture de rupture isolée et invariance au futur vérifiées. Recherche exploratoire, réserve 2022–26 fermée.
