# D1-280 ETHSUPPLY — historique trop ancien pour la route publique essayée

[Protocole](../../../research/s3r_d1/PROTOCOL_280_ETHSUPPLY.md) · [Code](../../../research/s3r_d1/ethsupply_d1_280.py) · [Mesures](metrics.json)

Le [point public Ethereum](https://ethereum.publicnode.com/) confirme le réseau 1, mais renvoie 4444 sur le bloc 9 000 000, indiquant que l’historique servi commence à 15 500 000. Le test s’arrête : aucun appel d’état à [USDC Ethereum](https://developers.circle.com/stablecoins/usdc-contract-addresses), aucun autre hôte, bloc, historique réservé, abonnement ou transaction. Cette route ne qualifie pas un état pré-2022 ; ne pas généraliser à tous les fournisseurs. Retenir la distinction entre horodatage de bloc et première publication d’une série. Deux relectures locales identiques. Aucun fit ni prédiction. Rejouer : `PYTHONPATH="$PWD/deps:$PWD" python -m research.s3r_d1.ethsupply_d1_280 --out out/d1-280`.
