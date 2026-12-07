# D1-323 WICKVETO — la contradiction corps/mèches ne donne pas une meilleure frontière

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/wickveto_d1.py) · [Agrégats](metrics.json)

Le fragment se ferme après la troisième contradiction entre le signe du corps et celui de l'asymétrie des mèches. Deux mots de mêmes distributions marginales mais de chronologies différentes produisent les coupes 6 et 15 en fixture. Pas d'effet d'une modification future ; ratios invariants à l'échelle.

Sur 1 826 jours, 1 706 ajustables, **74,2 %** des frontières adaptatives s'arrêtent à la première coupe autorisée (heure 6) : le mécanisme est moins variable qu'attendu. Ridge adaptatif **53,732 %**, fixe **54,351 %**, transporté d'une semaine **53,207 %**. Logistique adaptative **53,614 %**, fixe **53,546 %**. Aucun bras au-dessus de **TWIN 54,521 %**. Ridge adaptatif : 29 décisions réparées et 44 dégradées, −0,788 point face à TWIN (IC95 mensuel [−1,680 ; +0,064]), Brier 0,247729 contre 0,247736. Pas de retuning du compteur de contradictions sur les mêmes jours.

Bitstamp 2017–2021, empreintes dans les agrégats, seed bootstrap 20261207, 2 000 rééchantillonnages mensuels appariés. Embargo 20 jours, 90 TRAIN minimum. Deux répétitions bit pour bit, y compris les prédictions gardées privées ; réserve fermée. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/wickveto_d1.py --out daily323/a`.
