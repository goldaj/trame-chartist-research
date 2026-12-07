# D1-273 KRAKENEDGE — un bloc de six heures validé au curseur inclusif

[Protocole](../../../research/s3r_d1/PROTOCOL_273_KRAKENEDGE.md) · [Code](../../../research/s3r_d1/krakenedge_d1_273.py) · [Mesures](metrics.json)

Trois pages, deux lues en cache, une nouvelle. Le premier enregistrement de chaque nouvelle page reproduit exactement le dernier du lot précédent : deux lignes retirées, aucune autre exception. Le témoin à même ID mais prix/volume différent est rejeté. 200 434 octets au total dont 66 801 nouveaux. Minuit dépassé à la page 3 ; 2 709 transactions avant minuit, six heures peuplées. Relecture identique.

Signes de flux des six heures : Kraken concorde 6/6 avec Bitfinex et 5/6 avec Binance, avec et sans dernière seconde. Cela ne démontre ni indépendance, ni information pour J+1. Il s’agit d’un seul bloc, horodatage d’exécution seulement. Avant d’élargir : calculer le coût et fixer suffisamment de dates indépendantes ; à trois pages comme ici, 90 dates demanderaient déjà 270 requêtes et ne suffiraient pas pour une évaluation séparée. Aucun modèle, cible ou réserve.

Rejouer au cache : `PYTHONPATH="$PWD/deps:$PWD" python -m research.s3r_d1.krakenedge_d1_273 --out out/d1-273`.
