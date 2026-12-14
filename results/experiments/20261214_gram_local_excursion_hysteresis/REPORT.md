# GRAM : un retracement local recoupe malgré une pente persistante

La fixture vérifie 625 000 préfixes sur 78 125 flux. Inversion des signes et translation du niveau initial préservent les temps de coupe. Les deux jambes sont distinctes et la dernière observation ne compte pas deux fois. 56 652 flux coupés contre 12 280 pour l’avantage absolu depuis l’origine.

Sur 30 pas constitués de six motifs −2, −2, −2, +2, −1, le code absolu émet 0 coupe, le retracement local 6. Sur un déclin sans ressaut, le transducteur local n’émet rien. Ce rapport démontre une différence **structurelle** et non un bénéfice de prédiction. En marché, apparier à durée, extrêmes et cadence égaux et ne pas imposer un ordre entre plus hauts et plus bas d’une même bougie. [Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`).
