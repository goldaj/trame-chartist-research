# Protocole gelé — deux places spot en désaccord
Transposer le [filtre structurel](../20261211_gram_persistent_cross_market_conflict/REPORT.md) sur deux marchés spot (BTC/USD Bitstamp, BTC/USDT Binance), distinct du spot/perp H1-1332. Pour les douze minutes finissant à origine−5 min, signer log(clôture/ouverture) si valeur absolue ≥0,0005, sinon 0. Toute minute manquante exclut cette origine pour **tous** les bras, pas zéro imputé. Oppositions = signe Binance quand les deux signes sont non nuls et contraires. Le candidat ne conserve un signe qu’à la seconde opposition consécutive ou ultérieure de même sens. Comparer aux oppositions sans garde et au renversement de l’ordre des douze oppositions (même contenu et mêmes segments internes, direction d'arrivée inversée). **Orientation de clôture** : pour chaque bras prendre le dernier signe non nul dans la fenêtre, pondéré par 1/(1+nombre de minutes d’âge par rapport à la fin de fenêtre). Un comparateur de volume est exclu. Seule la minute de disponibilité commune participe, clôtures fournies comme horloge d’événements, pas réception attestée.

TRAIN novembre 2017, 2018, 2019 ; MON novembre 2020 et 2021 fixés à l’avance. Origines heures UTC ; CUT native avec seuil strict au prior. Par bras, une pente ridge pénalité quadratique 2 sur offset logit(CUT)−logit(prior), pas d’intercepte. BA appariées, réparations, détériorations, support et contraste contre CUT/les deux témoins ; bootstrap jours 2000 graine 1213 par année MON, verdict aussi par année. Ne retenir aucune variante si elle ne bat pas CUT et les deux témoins dans les deux années. Deux relectures monofil CPU. Archive Binance = USDT, pas garantie de parité dollar. Cette cohorte n'est pas confirmatoire ; réserve 2022–26 fermée. Empreinte CUT `ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546`. Aucun prix par cas publié.

```
0ebedd17183039d66b8a11bd85b0726b9cd7e0072a02f1ce69152ba6e98d7871  binance_minute_5/BTCUSDT-1m-2017-11.zip
930aa36136ca5f814fcd16765feb637d6e56f16c080f32291a207d0ae66b6572  binance_minute_5/BTCUSDT-1m-2018-11.zip
6a896c7a603a2c8deb12233e53c3f8fbc2676b8c0b7b85fcf53a3b57fad021d7  binance_minute_5/BTCUSDT-1m-2019-11.zip
07ff8e3aa21d340a9e25c32644a4cd6c15e4280879d39815159eb5c858895488  binance_minute_5/BTCUSDT-1m-2020-11.zip
cb4cf36e1590663a803b28261189a719fd00bc1d8eef672378df02a934862df2  binance_minute_5/BTCUSDT-1m-2021-11.zip
4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e  input/BTCUSD_bitstamp_1min_2017.csv.gz
5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822  input/BTCUSD_bitstamp_1min_2018.csv.gz
0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c  input/BTCUSD_bitstamp_1min_2019.csv.gz
cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532  input/BTCUSD_bitstamp_1min_2020.csv.gz
3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70  input/BTCUSD_bitstamp_1min_2021.csv.gz
```
