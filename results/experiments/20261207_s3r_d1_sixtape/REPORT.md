# D1-252 SIXTAPE — bande signée de six heures qualifiée

[Protocole](../../../research/s3r_d1/PROTOCOL_252_SIXTAPE.md) · [Code](../../../research/s3r_d1/sixtape_d1_252.py) · [Mesures](metrics.json)

10 octobre 2019, 18–24 h UTC : 4 406 transactions Bitfinex BTCUSD, en 187 436 octets, sans plafond atteint ni doublon ou inversion ; 6/6 heures peuplées. Première heure identique au pilote (837 transactions). 77 334 agrégats Binance BTCUSDT sur la même fenêtre. Signes du déséquilibre de notionnel concordants sur 4/6 blocs horaires avec et sans la dernière seconde. Aucun mélange USD et USDT. Deux exécutions donnent les mêmes mesures.

Cela qualifie l’extraction bornée sur ce bloc, pas l’exhaustivité de l’archive, l’heure de réception, ni un pouvoir prédictif. Aucun modèle, cible ou réserve utilisé. Fixer un petit calendrier distinct avant d’étendre ; si la couverture est trop faible, ne pas adapter les origines au résultat.

Rejouer en cache : `PYTHONPATH="$PWD/deps:$PWD" python -m research.s3r_d1.sixtape_d1_252 --out out/d1-252`.
