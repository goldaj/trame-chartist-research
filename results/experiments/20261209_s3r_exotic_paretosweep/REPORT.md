# H1-925 · PARETOSWEEP
Une bougie bat au moins deux compromis corps/mèche de la frontière passée, sans battre les records connus sur l’un ou l’autre axe. L’appartenance à la frontière est mise à jour en ligne et les doublons ne comptent jamais deux fois. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/paretosweep_h1_925.py) · [Agrégats](metrics.json).

Sur **43 800 origines** : **1 919** fermetures M1, médiane 16 min, soit 4,38 % contre seulement 0,36 % en TRAIN long (125 sur 35 044). Sur ce lot, **55,711 %** contre **55,714 % CUT** (écart −0,004 point, IC par mois de −0,094 à +0,094). Le TRAIN court donne 55,705 %. Le candidat change 461 décisions et détériore le Brier.
- Si on accepte aussi les records sur les axes, 2 994 fermetures et 55,756 % (TRAIN long). Si on oublie la frontière, 35 182 fermetures mais 55,547 %. Pas d’avantage établi pour la règle principale ; le régime de couverture change fortement entre périodes.
- M5 longue : 346 fermetures, 55,705 % ; seulement 12 fermetures communes M1/M5, pas assez pour comparer sur ce sous-ensemble.

Tests du calcul en ligne, déduplication et énumération indépendante, replays CPU finaux identiques octet pour octet ; données et prévisions par origine non publiées, réserve 2022–26 fermée.
