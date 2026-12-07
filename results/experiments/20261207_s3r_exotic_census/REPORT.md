# H1-406 CENSUS : fermer après lecture d'un alphabet

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/census_h1.py) · [Agrégats](metrics.json)

Le premier fragment se ferme dès que les quatre couples hausse/baisse ont été observés dans la fenêtre. La fixture sépare deux mots de mêmes signes comptés et de mêmes amplitudes, mais ordonnés différemment (coupe 6 contre repli 12). Les descripteurs sont invariants à une dilatation des rendements ; modifier les prix au-delà de l'origine ne change pas le mot.

Sur 43 800 origines, 43 056 ajustables, complétion sur 41 034. Avec ridge, CENSUS **55,654 %**, coupe fixe **55,639 %**, coupe transportée d'une semaine **55,648 %**. Le gain sur fixe (+0,015 point, IC 95 % [−0,059 ; +0,082]) n'est pas établi. Le contrôle transporté conserve presque l'histogramme de longueurs mais pas leur association avec les prix présents. Avec correction logistique, **55,693 %** adaptatif contre **55,712 %** fixe. Aucun ne dépasse **CUT 55,714 %** ; ridge adaptatif répare 204 décisions et en dégrade 231. L'adaptatif ridge contre CUT donne −0,060 point, IC [−0,151 ; +0,028].

Bitstamp 2017–2021, empreintes dans les agrégats, seed bootstrap 20261207 et 2 000 rééchantillonnages mensuels appariés. Embargo 20 h, 720 TRAIN minimum, repli identique. Deux exécutions bit pour bit, y compris les prédictions gardées privées ; la réserve reste fermée. Commande (depuis la racine des données reproduites) : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/census_h1.py --out exotic406/a`. Pas de retuning de l'alphabet sur ce lot.
