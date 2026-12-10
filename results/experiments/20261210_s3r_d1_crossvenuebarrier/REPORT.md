# D1-906 · Transfert inter-places des deux barrières

Sur **716** dates communes de 2020–21, avec le même modèle et les mêmes cibles Bitstamp, on obtient **54,797 %** avec les entrées Binance, **55,127 %** avec les entrées Bitstamp, **56,381 % TWIN**. Écart de Binance contre TWIN −1,584 point (IC mensuel [−3,150 ; −0,073], descriptif). La première coupe change sur 21 dates (41 fermetures Binance, 43 Bitstamp). Le témoin sans coupe donne 55,078 % Binance ou 55,384 % Bitstamp avec le TRAIN long, également sous TWIN. La différence USD/USDT empêche d’isoler l’effet de la place et le test ne vaut pas validation hors période.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/888318556300e7855c7dc8e3d1467aee578ab02b), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/crossvenuebarrier_d1_906.py /tmp/trame-d906`. Aucun prix ou cas publié, aucune réserve.
