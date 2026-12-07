# D1-217 — DOVETAIL : le profil de volume par niveau de clôture ne bat pas TWIN

Pour chaque bande logarithmique du jour, le token encode la part du volume et sa part signée par le prix horaire. Ce profil affecte tout un volume à la clôture de la bougie, pas aux véritables niveaux des transactions.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| DOVETAIL | 53,6647 % | 0,247864 | 55 |
| Heures de poids uniforme | 54,2238 % | 0,247789 | 58 |
| Volume tourné de sept heures | 53,6305 % | 0,247811 | 103 |

−0,856 point vs TWIN, IC95 % apparié [−1,885 ; +0,090] ; une année sur cinq devant TWIN. La pondération par volume n'améliore pas le témoin uniforme, et le Brier est plus élevé. Pas de nouveau repère.

1 826 clôtures 2017–21 ; fixtures volume, signe, plat, trou, échelle et futur ; deux exécutions identiques. Protocole `42e1dea27387cb92fd5d7d6c6fcf2705c51e1c5f`. Code `research/s3r_d1/dovetail_d1_217.py` ; `python -m research.s3r_d1.dovetail_d1_217 --out daily217`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
