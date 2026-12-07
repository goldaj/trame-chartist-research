# D1-258 TAPESPRING — deux nouveaux blocs appariés

[Protocole](../../../research/s3r_d1/PROTOCOL_258_TAPESPRING.md) · [Code](../../../research/s3r_d1/tapespring_d1_258.py) · [Mesures](metrics.json)

14 mars et 11 avril 2019, six heures chacune qualifiées, 1 947 puis 8 509 transactions Bitfinex. Signes synchrones 3/6 et 1/6 ; en retardant Binance d'une heure 2/5 et 3/5. Les agrégats ne changent pas en retirant la dernière seconde. Deux GET bornés, 450 157 octets ; Deux lectures identiques.

Cumul 17/36 heures concordantes sur six dates. Ce décompte décrit un petit échantillon de couverture ; aucune indépendance supposée, aucun renseignement sur la direction future. Pas de modèle, d’ouverture de cible ou de réserve. Faire une pause dans les acquisitions avant qualification d'une porte D1 à couverture utile, plutôt que d'empiler des blocs dont on n’a pas chiffré le nombre nécessaire.

Rejouer en cache : `PYTHONPATH="$PWD/deps:$PWD" python -m research.s3r_d1.tapespring_d1_258 --out out/d1-258`.
