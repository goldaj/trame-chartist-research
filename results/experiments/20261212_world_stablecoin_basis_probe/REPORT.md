# Stablecoins : 85 heures où les trois bandes de cotation ne coïncident pas

[Protocole](PROTOCOL.md) · [Code](check.py). [Binance Vision, bougies publiques](https://github.com/binance/binance-public-data/blob/master/README.md), spot USDC/USDT, BUSD/USDT et TUSD/USDT, mars 2020. Chaque ZIP correspond à son SHA officiel. 743 lignes par série sur 744 heures calendaires ; l'ouverture du 4 mars à 10 h UTC manque partout. Chacune a une bougie raccourcie à 09 h UTC (environ 21 min 49 s) : la vérification stricte a d'abord arrêté le script, puis ces trois lignes ont été explicitement mises en quarantaine selon le protocole. Aucun remplissage. **742 heures communes** avec transactions et clôtures valides.

**85/742 heures (11,46 %)** : au moins un stablecoin ne se situe pas dans la même bande que les deux autres, avec bande centrale ±5 points de base autour de 1 USDT. Sur 740 transitions horaires consécutives, **366 (49,46 %)** voient les trois signes identiques et non nuls, **215 (29,05 %)** voient au moins un actif progresser et un autre reculer. Cela distingue mouvement commun et dispersion sans attribuer l'un à l'USDT, au dollar ou à un émetteur. Pour cette attribution, il faudrait une cotation USD indépendante et une comparaison à source/date appariées. Mois atypique, aucun marqueur BTC ou score calculé.

| Paire | SHA-256 du ZIP |
|---|---|
| USDCUSDT | `31aad0eb04dc26dabf90616d5e56d0f32ad0a036977b49b5dba696ec67b0f1d0` |
| BUSDUSDT | `d745f40dadfd83378e96c1b0767497ccca468a46a648ef89f6a2df131d1d2c91` |
| TUSDUSDT | `1ed32aad0b2dcd140eec9064847f104059c53648c63ce041d7e7f01e08c320d7` |

`python check.py <cache-privé>`. Statistiques dérivées des données historiques Binance Vision, recherche non commerciale, [conditions Binance](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md), CC BY-NC-SA 4.0 pour ces statistiques. Aucun cours, volume, ordre, signal en temps réel ni lecture de réserve.
