# D1-277 SUPPLYMAP — une source quotidienne dense à qualifier

[Protocole](../../../research/s3r_d1/PROTOCOL_277_SUPPLYMAP.md) · [Code](../../../research/s3r_d1/supplymap_d1_277.py) · [Mesures](metrics.json)

[Coin Metrics, documentation de l'API](https://docs.coinmetrics.io/getting-started). 1 094/1 094 dates UTC communes, 1 janvier 2019–29 décembre 2021, séries `usdc` et `usdt_eth`, métrique `SplyCur`. Une seule réponse de 192 291 octets, aucune pagination ni réserve. Variations USDC : 664 positives, 429 négatives ; USDT-ETH : 124 positives, 31 négatives et 938 nulles. Deux relectures identiques.

La bande couvre assez de dates pour envisager un test mais **ne prouve pas l'heure de première disponibilité**. La source est révisable, et le périmètre historique précis des codes doit être vérifié avant d’interpréter l’offre. Ne pas traiter ces niveaux comme des achats BTC, ne pas sommer les devises, ni généraliser `usdt_eth` à tout USDT. Prochain pas : comparer date de mesure, révisions et horloge de l’état on-chain ; à défaut, marquer tout test décalé comme rétrospectif non exploitable. Aucun fit, score ou preuve directionnelle.

Rejouer au cache : `PYTHONPATH="$PWD/deps:$PWD" python -m research.s3r_d1.supplymap_d1_277 --out out/d1-277`.
