# H1-523 EXCHANGEGAP
Déduire de l'historique, plutôt qu'imposer, la part de la variation USDC/USDT à soustraire de l'écart de clôtures entre Binance BTC/USDT et Bitstamp BTC/USD. [Protocole](PROTOCOL.md) gelé avant calcul (`4e5a841`). 43 800 origines, 17 336 admissibles, 15 933 ajustables ; cache 2020–21 vérifié, garde d'une heure. Le coefficient appris change de signe et va de −0,366 à +0,780. Sur les mois évalués, le carré moyen de l'écart horaire **augmente de 5,24 %** au lieu de diminuer, par rapport à aucune conversion. Le témoin retardé diminue ce carré de 1,29 %. Ce sont des clôtures, pas des prix exécutables ni une preuve de parité ou d'arbitrage.

| Canal | Exactitude équilibrée | Brier |
|---|---:|---:|
| Conversion apprise dans le passé | 55,680 % | 0,245641 |
| Taux stable retardé | 55,680 % | 0,245642 |
| Sans conversion | 55,676 % | 0,245642 |
| Coefficient fixe 1 | 55,708 % | 0,245642 |
| CUT | 55,714 % | 0,245642 |

33 décisions changées. Écart face à CUT −0,034 point (IC mensuel 95 % [−0,059 ; −0,013]), aucun gain établi face aux témoins. Objectif 60 % non atteint, réserve hors essai.

[Code](../../../research/token_grammar/exchangegap_h1.py), [métriques](metrics.json). Fixtures : coefficient connu, échelle, trou et futur. Deux exécutions CPU, fichiers de résultats et prévisions locales identiques octet pour octet.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.exchangegap_h1 exotic523/a
```
