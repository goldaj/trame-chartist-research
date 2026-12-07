# D1-313 NFCIVINTAGE — export CSV bloqué

[Protocole](../../../research/s3r_d1/PROTOCOL_313_NFCIVINTAGE.md) · [Code](../../../research/token_grammar/nfcivintage_d1.py) · [Mesures](metrics.json)

L'[interface de vintages NFCI](https://alfred.stlouisfed.org/series/downloaddata?seid=NFCI) annonce des versions passées ; les requêtes CSV bornées pour les 18 et 25 mars 2020 ont toutes deux renvoyé **503**. Le blocage ne prouve pas l'absence des vintages. Aucun CSV utilisable, aucune mesure d'écart ou de révision, aucune nouvelle tentative sur cette route. La [Fed de Chicago](https://www.chicagofed.org/research/data/nfci/current-data) documente un rythme hebdomadaire avec révisions, donc ne pas substituer la série actuelle à des états historiques.

Trois cas de test sur le schéma (dont mauvais millésime et doublon), diagnostic local rejoué à l'identique. Aucun ajustement, prix BTC ou réserve. Pour cette famille, chercher plutôt des éditions datées de première main.
