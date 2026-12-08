# H1-484 REPLAYGATE — trop peu de désaccords récents pour arbitrer
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/replaygate_h1.py) · [Agrégats](metrics.json)

CUT et [VENUERANK](../20261208_s3r_exotic_venuerank/REPORT.md) sont en désaccord sur 396 des 36 726 origines ajustables (1,08 %). Le sélecteur cherche, à chaque désaccord, au moins huit désaccords déjà résolus dans les 168 heures antérieures. Il en trouve deux en médiane et six au maximum ; le témoin retardé en trouve deux et au maximum sept. **Les deux sélecteurs ne basculent jamais.**

Ils reproduisent donc CUT à 55,714 % sur 43 800 origines. Choisir VENUERANK systématiquement corrige 176 décisions mais en dégrade 220 et atteint 55,614 %. Cela documente un manque de support, pas une victoire du sélecteur. Ne pas baisser le seuil sur ce même résultat pour provoquer des bascules. Une piste distincte serait d'apprendre une condition sur plusieurs candidats réellement complémentaires et de contrôler séparément la fréquence des choix. Réserve 2022–26 fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/replaygate_h1.py exotic484/a`. Archive H1-483 vérifiée par empreinte, identités des dates et des cibles vérifiées. Deux répétitions exactes ; SHA-256 agrégat `e62f0de7a6ad43020e1835106950bde5143a91ec161fe23a62feb106d4ec7238`, archive privée `b5e9b90a0fe34bca048df2c9107652b931a02f3b92e793d2803e3211496828a2`.
