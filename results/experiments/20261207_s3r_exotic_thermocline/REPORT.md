# H1-282 — THERMOCLINE : l'accord entre le perp BTC et ETH/BTC ne bat pas CUT

Deux champs de synchronisation (moyenne des produits et accord des signes) prolongent des amplitudes du mark/index futures BTCUSDT et des rendements spot ETH/BTC déjà clos, sans conversion de devise. Tous les bras utilisent la même intersection et CUT exact hors couverture.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT gelé | 55,7143 % | 0,245642 | — |
| THERMOCLINE | 55,6535 % | 0,245662 | 178 |
| Sans interactions | 55,6670 % | 0,245648 | 106 |
| ETH/BTC retardé d'un jour | 55,7314 % | 0,245659 | 78 |

−0,061 point vs CUT, IC95 % [−0,134 ; +0,007] point. 3/10 mois actifs au-dessus de CUT, aucun au-dessus du témoin retardé. Le +0,017 point ponctuel du témoin retardé n'est pas une amélioration confirmée face à CUT. Sur 43 800 origines, 8 504 admissibles et 7 112 ajustées ; cette couverture ne doit pas être extrapolée à toute la période.

Deux exécutions identiques, fixtures de date, trou, échelle, alignement, labels. Une variable de compte héritée d'un modèle de code a été corrigée (métadonnées uniquement). Protocole `ed04fd3cdd0814475cd8994d042daea7370097e0`. Code `research/s3r_exotic/thermocline_h1_282.py` ; `python -m research.s3r_exotic.thermocline_h1_282 --out exotic282`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
