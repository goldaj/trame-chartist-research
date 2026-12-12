# J+1 : l’effacement quotidien ne relève pas TWIN avec ou sans or

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Automate](../20261212_gram_signed_survivor_stack/REPORT.md). Sur **1 826 jours**, la lecture de BTC/USD quotidien donne **54,648 %** contre **54,521 %** pour TWIN, 75 erreurs corrigées et 72 ajoutées. L'intervalle de l'écart par mois est **[−1,264 ; +1,545] points**. Brier quasi identiques (0,247734 contre 0,247736). Aucun gain démontré.

Sur **484 jours appariés** et lectures à 22:00 UTC, deux heures avant l'origine (la cible garde sa clôture à minuit) :

| Bras | Précision équilibrée | Brier | Émissions | Réparées / ajoutées |
|---|---:|---:|---:|---:|
| TWIN | 56,188 % | 0,247468 | 0 | – |
| BTC/USD | 55,737 % | 0,246793 | 60 | 16 / 18 |
| Ratio BTC/PAXG approché | 54,749 % | 0,247787 | 61 | 15 / 22 |
| Accord quand les deux piles, BTC et or, émettent séparément | 56,569 % | 0,247174 | 4 | 2 / 0 |

L’accord ne modifie que deux décisions et son intervalle de gain débute à zéro. Le ratio, qui ne convertit pas l'écart stablecoin/USD, ne bat pas le prix seul. Pas de sélection de bras sur ce lot, ni de prétention à l’or spot natif Hyperliquid. Le PAXG ne couvre pas toute l'histoire. Les agrégats dérivés de PAXG/USDT créditent [Binance Vision](https://data.binance.vision/) et sont publiés à des fins de recherche selon [les conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md) et [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ; aucun prix ou fichier par cas publié.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_d1_stack_gold_clock/check.py results/experiments/20261212_gram_signed_survivor_stack/check.py RÉPERTOIRE_PAXG803`. La réserve reste fermée et le compteur canonique ne change pas.