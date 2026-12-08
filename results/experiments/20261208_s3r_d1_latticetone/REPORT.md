# D1-426 LATTICETONE
Faire dialoguer sur huit jours les signes du prix, des transactions par bloc et des frais BTC par transaction. [Protocole](PROTOCOL.md) gelé avant calcul (`2339f6a`). 1 826 origines / 1 706 ajustables ; garde de trois jours après fin de date UTC. [Export rétrospectif Coin Metrics](https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?assets=btc&metrics=BlkCnt%2CTxCnt%2CFeeTotNtv&frequency=1d&start_time=2015-01-01&end_time=2021-12-29&page_size=10000), cache validé par BLOCKCLOCK, pas de preuve du millésime effectivement distribué ; ce test ne suffit pas pour l'usage prospectif. 1 651 fenêtres (96,78 %) diffèrent sur au moins un produit du témoin décalé.

| Bras | Exactitude équilibrée | Brier |
|---|---:|---:|
| Même date | 54,512 % | 0,247706 |
| Réseau retardé de sept jours | 54,037 % | 0,247677 |
| Produit des marges | 53,842 % | 0,247692 |
| Marges seules | 53,944 % | 0,247682 |
| TWIN | 54,521 % | 0,247736 |

186 décisions modifiées. Écart face à TWIN −0,008 point (IC mensuel apparié 95 % [−1,492 ; +1,489]), avantage nominal face aux témoins mais tous les contrastes directionnels recoupent zéro. Brier légèrement meilleur que TWIN et moins bon que les témoins. 70 % non atteint, aucune réserve ouverte.

[Code](../../../research/token_grammar/latticetone_d1.py) et [métriques](metrics.json). Fixtures : séparation à marges égales, causalité et refus de date manquante. Deux exécutions CPU, agrégats et sorties privées identiques octet pour octet.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.latticetone_d1 daily426/a
```
