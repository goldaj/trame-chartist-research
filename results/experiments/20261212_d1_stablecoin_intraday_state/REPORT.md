# Une clôture quotidienne efface souvent la dispersion passée

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu sur les trois fichiers épinglés par [WORLD](../20261212_world_stablecoin_basis_probe/REPORT.md), du 1 au 31 mars 2020. 30 jours UTC complets ; le 4 mars écarté car deux créneaux ne sont pas valides. Une dispersion est un désaccord entre les bandes de cotation à ±5 points de base contre 1 USDT.

| Observation | Jours (sur 30) |
|---|---:|
| Dispersion à n'importe quelle heure | 20 |
| Dispersion encore visible à minuit UTC | 7 |
| Dispersion pendant ≥6 heures cumulées | 6 |
| Dispersion présente mais non visible à minuit | 13 |
| Dispersion ≥6 h mais non visible à minuit | 1 |

Le dernier état rate **13/20 jours** où il s'est passé quelque chose, mais seulement **1/6** des cas dépassant six heures. L'écart entre « au moins une heure » et « au moins six heures » compte davantage qu'un simple enrichissement de la dernière bougie. Ces états ne font aucune inférence sur l'USD réel. Pour un futur J+1, comparer durée ou fraction d'heures (sans lire la journée cible) à clôture seule et au témoin qui permute les heures conservant l'histogramme. Aucune cible BTC, aucun score, réserve intacte.

`python check.py <cache de WORLD>`. Statistiques de recherche non commerciale dérivées de [Binance Vision](https://github.com/binance/binance-public-data/blob/master/README.md), CC BY-NC-SA 4.0, [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Pas de cours, volumes ou sorties par origine publiés.
