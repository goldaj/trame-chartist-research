# D1-403 SLOOSGAP20 — une édition comparable, un supplément distinct
[Protocole](PROTOCOL.md) · [Code](../../../research/s3r_d1/sloosgap20_d1_403.py) · [Agrégats](metrics.json)

- L’[enquête de janvier 2020](https://www.federalreserve.gov/data/sloos/sloos-202001.htm) pose la même question C&I que les 19 éditions reconstituées. Le [tableau](https://www.federalreserve.gov/data/sloos/sloos-202001-table-1.htm) donne un resserrement net de 0,00 % pour les grandes et moyennes entreprises et de −1,45 % pour les petites. Le résumé affiche le 3 février et le tableau le 30 janvier. Qualifier le PDF et les effectifs avant d'ajouter cette édition à la série horodatée.
- L’[enquête supplémentaire de septembre 2020](https://www.federalreserve.gov/data/sloos/sloos-202009.htm) porte sur le programme Main Street Lending Program depuis le début de l'inscription des prêteurs ; la première question du [tableau](https://www.federalreserve.gov/data/sloos/sloos-202009-table1.htm) n'est pas la question régulière sur les deux classes d'entreprises. Elle n'est ni imputée ni traitée comme une observation comparable.

Vingt tableaux réguliers sont ainsi documentés, dont dix-neuf avec heure déclarée à ce stade. Aucun changement de pilote, aucune jointure BTC, réserve fermée.

Rejouer `PYTHONPATH=$PWD/deps:$PWD python research/s3r_d1/sloosgap20_d1_403.py --fetch` puis sans `--fetch`. Deux lectures exactes ; SHA-256 `2c56d41526950f2e5ecc4e034b3460b2f573ad23d4735133e21f56b164420a13`.
