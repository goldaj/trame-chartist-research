# H1-617 — CLAIMINDUSTRYGAP : raccorder deux fréquences sans confondre leurs périodes

[Protocole gelé](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/claimindustrygap_h1.py) · [Corpus industriel D1-520](../../../research/token_grammar/industrynormal_d1.py)

Les six paires prédéfinies du premier semestre 2019 sont vérifiées dans les éditions d'époque. Les heures imprimées sont **8 h 30 ET** (DOL) et **9 h 15 ET** (Fed), pas des heures de première réception. Le point d'entrée H1 est la première heure UTC entière strictement après la marge de 60 minutes ; J+1, le minuit UTC suivant. Les deux dates hebdomadaires sont les samedis respectivement à 5 et 12 jours du communiqué DOL ; elles ne désignent pas le mois de référence G.17.

| Communiqué DOL | Communiqué G.17 | Écart H1 | Écart D1 | Demandes initiales / indemnisées |
|---|---|---:|---:|---|
| [2019-01-17](https://oui.doleta.gov/press/2019/011719.pdf#page=1) | [2019-01-18](https://www.federalreserve.gov/releases/g17/20190118/g17.pdf#page=1) | 25 h | 1 j | − / + |
| [2019-02-14](https://oui.doleta.gov/press/2019/021419.pdf#page=1) | [2019-02-15](https://www.federalreserve.gov/releases/g17/20190215/g17.pdf#page=1) | 25 h | 1 j | + / + |
| [2019-03-14](https://oui.doleta.gov/press/2019/031419.pdf#page=1) | [2019-03-15](https://www.federalreserve.gov/releases/g17/20190315/g17.pdf#page=1) | 25 h | 1 j | + / + |
| [2019-04-11](https://oui.doleta.gov/press/2019/041119.pdf#page=1) | [2019-04-16](https://www.federalreserve.gov/releases/g17/20190416/g17.pdf#page=1) | 121 h | 5 j | − / − |
| [2019-05-09](https://oui.doleta.gov/press/2019/050919.pdf#page=1) | [2019-05-15](https://www.federalreserve.gov/releases/g17/20190515/g17.pdf#page=1) | 145 h | 6 j | − / + |
| [2019-06-13](https://www.dol.gov/sites/dolgov/files/OPA/newsreleases/ui-claims/20190982.pdf#page=1) | [2019-06-14](https://www.federalreserve.gov/releases/g17/20190614/g17.pdf#page=1) | 25 h | 1 j | + / + |

**6/6** paires ont moins de 7 jours d'écart aux deux horloges ; il ne reste cependant que **23 heures** dans cette fenêtre lors de la publication industrielle du 15 mai. Ce chiffre est une durée maximale pour **cette édition figée des demandes**, pas la durée d'information exclusive : une nouvelle édition hebdomadaire peut arriver avant. Les signes divergent dans **2/6** éditions. Aucune valeur révisée ultérieurement n'est injectée. La source ETA directe de juin n'a pas répondu ; la copie officielle OPA vérifiée est celle valable pour le test.

Ce sont six cas de qualification, pas six signaux indépendants ni un score BTC. Deux exécutions donnent le même JSON octet pour octet ; aucun entraînement, aucune lecture de la réserve.
