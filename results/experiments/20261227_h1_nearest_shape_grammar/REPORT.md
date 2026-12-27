# H+1 · Mémoire associative des formes

[Protocole avant calcul](PROTOCOL.md). 8751 TRAIN 2018, 2910 DEV 2019, six bras. 16 fichiers natifs vérifiés. Voisins exclusivement TRAIN, tri stable et norme L2 par trajectoire. Fixtures PASS, deux exécutions identiques, aucune réserve.

| Bras | BA | Brier | Δ LAST pp | Borne 5% pp | Δ SHAPE pp | Borne 5% pp | Réparations / dégradations vs LAST |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 56.004 % | 0.24637 | 0.000 | 0.000 | 1.144 | -0.777 | 0 / 0 |
| SHAPE | 54.860 % | 0.24725 | -1.144 | -3.069 | 0.000 | 0.000 | 458 / 493 |
| MAG | 49.707 % | 0.25394 | -6.297 | -8.181 | -5.153 | -7.189 | 627 / 811 |
| BAG | 51.400 % | 0.25191 | -4.604 | -6.456 | -3.460 | -5.617 | 543 / 678 |
| REVERSE | 51.633 % | 0.25369 | -4.371 | -6.473 | -3.227 | -5.512 | 669 / 798 |
| SAME | 54.753 % | 0.24744 | -1.251 | -2.491 | -0.107 | -1.405 | 249 / 287 |

**Conclusion** : SHAPE 54,860 % dépasse descriptivement les témoins MAG 49,707 %, BAG 51,400 % et REVERSE 51,633 %, mais reste sous LAST 56,004 %. SAME 54,753 %. Les trajectoires analogues ordonnées portent davantage d'information que ces témoins dégradés, sans gain de direction contre signe simple. La distance et k=64 ont été fixés avant calcul, pas de retune. Aucun CUT apparié, aucune promotion.

Rejouer : `python run.py dossier_2018_01_06 dossier_2018_07_09 dossier_2018_10_12 dossier_2019 > metrics.json`. [Runner](run.py), [agrégats](metrics.json), dont scores par bloc, SHA256 `309b0601b38faf0ce82f7bd7b8a047b89cb8fc37cacb9e71c233e0025bd4aa71`. Aucun prix brut, trajectoire, poids ou résultat individuel publié.
