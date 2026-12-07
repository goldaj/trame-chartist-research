# H1-277 — PRISM : trois degrés de capacité sur les mêmes prévisions

Des produits de Legendre enrichissent les marges CUT, WHOLE et HOUR sans nouvelle observation. La fixture de parité confirme que l'interaction cubique apprend un signal invisible au degré deux. Sur BTC, capacité et direction ne progressent pas ensemble.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT gelé | 55,7143 % | 0,245642 | 0 |
| Linéaire, 3 champs | 55,6551 % | 0,245615 | 403 |
| Quadratique, 9 | 55,6639 % | 0,245619 | 456 |
| PRISM cubique, 19 | 55,6215 % | 0,245601 | 832 |
| Linéaire dupliqué, 19 | 55,6551 % | 0,245615 | 403 |

Le cubique perd 0,093 point directionnel vs CUT (IC95 % [−0,231 ; +0,056]) et réduit le Brier de 0,0167 % relatif. 21/59 mois devant CUT ; pas de gain établi. Les copies avec poids adapté reproduisent les prévisions linéaires à 1,11e−16 près. Ce test isole la richesse du décodeur ; il ne teste pas une durée d'entraînement plus longue.

Cache 2017–21 ; fixture, futur et labels test ; deux exécutions identiques, aucun ordre, GPU, donnée réservée ni téléchargement. Protocole `100aa3ae02dc01afd66151c255906fac54fdef66`. Code `research/s3r_exotic/prism_h1_277.py` ; `python -m research.s3r_exotic.prism_h1_277 --out exotic277`. [Métriques](metrics.json).
