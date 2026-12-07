# D1-249 TWOSIDEHOUR : L’heure Bitfinex–Binance montre un accord partiel des signes

[Protocole](../../../research/s3r_d1/PROTOCOL_249_TWOSIDEHOUR.md), gelé à `6eff677f1df0355ec72a6055172a65994f4e4476`.

837 trades Bitfinex BTC/USD sur l’heure du 10 octobre 2019, 18 h UTC, 35 412 octets. Les 33 lignes de la première minute correspondent exactement à D1-248. Un compteur de première minute (variable écrasée) a été corrigé puis rejoué sur le cache avant publication, sans effet sur la comparaison. 12 460 agrégats Binance BTC/USDT au même intervalle. **3/6 signes concordent** à dix minutes, idem sans la dernière seconde ; aucune bascule de signe sur cette seule coupure pour l’une ou l’autre place. Avec le témoin Binance à la tranche précédente, 4/5 concordent ; ne pas inférer un décalage sur cinq exemples. Comparaison notionnelle interne à chaque place, non pooling USD/USDT. L’horodatage de réception n’est pas observé. Aucun fit ni label lu, une heure n’établit pas la couverture de FLOW-D1.

`python -m research.s3r_d1.twosidehour_d1_249 --out daily249` ; deux replays CPU identiques. Aucun événement, prix ni vecteur individuel publié ni réserve ouverte.
