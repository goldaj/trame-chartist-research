# H1-994 · Transfert inter-places des deux barrières

Sur **17 333** heures communes préspécifiées de 2020–21, avec le même modèle entraîné sur Bitstamp et les mêmes cibles, le test donne **55,182 %** avec les entrées de Binance, **55,193 %** avec les entrées de Bitstamp et **55,276 % CUT**. Face à CUT : −0,094 point pour Binance (IC apparié [−0,240 ; +0,063]). Les coupes changent dans **258** fenêtres ; Binance en ferme 542 et Bitstamp 534. Le TRAIN récent donne 55,318 % dans la version Binance, mais le témoin Binance sans coupe a exactement ce même score global. Ce transfert est comparatif, pas une confirmation indépendante ; la quote diffère entre USD/USDT.

La première exécution de diagnostic a joint aussi 2017–19, présentes dans le cache. Le résultat ci-dessus rétablit explicitement la fenêtre 2020–21 fixée dans le protocole, sans modifier l’apprentissage. Double rejeu identique, réserve fermée.

Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/crossvenuebarrier_h1_994.py /tmp/trame-h994`. Aucun prix ou cas publié.
