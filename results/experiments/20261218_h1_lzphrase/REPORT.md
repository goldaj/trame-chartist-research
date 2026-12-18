# TRAME H+1 : phrases de longueur variable façon LZ78

**Aucun gain.** À dates identiques, le découpage en phrases obtient **54,724 %**, contre **55,308 %** pour CUT, **54,898 %** pour le témoin statique et **54,834 %** après permutation des minutes. Écart apparié à CUT : −0,584 point, IC 95 % par blocs journaliers [−0,863 ; −0,315]. Écart au statique : −0,174 point [−0,349 ; −0,006].

| Variante | 2020 | 2021 | Réparées / introduites contre CUT |
|---|---:|---:|---:|
| CUT | 56,830 % | 53,807 % | — |
| Statiques | 56,420 % | 53,397 % | 282 / 367 |
| Phrases réelles | 56,141 % | 53,327 % | 292 / 407 |
| Phrases permutées | 56,410 % | 53,281 % | 280 / 376 |

Le découpage est adaptatif à l'intérieur de chaque heure, mais n'ajoute pas ici de signal directionnel à l'alphabet utilisé. Ce résultat ne tranche pas pour un dictionnaire qui persisterait entre heures. 26 277 heures TRAIN, 17 520 MONITOR, labels vérifiés, pas de retouche ni de lecture de la réserve 2022–26.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive-bitstamp> <exotic115.npz>`. [Protocole](PROTOCOL.md), [code](run.py), [métriques](metrics.json). Empreintes avant calcul : protocole `b17857c9b9746f6b84d0005dbf800b2065859797b4be3590091d225832690522` ; code `7b31b481c328c0d98c66735b6c94369f6d0d6a57935ffc5ea432569f92d44e0c`.
