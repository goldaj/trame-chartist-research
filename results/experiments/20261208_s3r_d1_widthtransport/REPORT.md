# D1-421 WIDTHTRANSPORT — transporter les coupes d’hier sans lire les signes d’aujourd’hui

Les calendriers de coupures d’hier et de la semaine précédente sont réappliqués aux prix actuels. Sur 1 706 fenêtres ajustables, ils reproduisent la cadence moyenne du candidat dynamique : **47,95 %** de mots clos longs pour le vrai calendrier, **47,96 %** pour celui d'hier et **47,98 %** pour celui d'il y a sept jours. Leurs frontières diffèrent pourtant sur **68,05 %** et **67,41 %** des fenêtres. La part de fragments ouverts est d'environ 27,3 % pour les trois, contre 60,8 % pour l'ancien témoin à retard interne de D1-420.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| Coupes dynamiques du jour | 53,215 % | 0,247799 | 192 |
| Coupes fixes | 53,020 % | 0,247912 | 234 |
| Coupes d'hier | 52,470 % | 0,247899 | 201 |
| Coupes d'il y a sept jours | 52,054 % | 0,247882 | 233 |
| Marges seules | 52,707 % | 0,247774 | 188 |

Face au témoin à un jour, +0,746 point, IC mensuel à 95 % [−0,393 ; +1,875]. Face au témoin à sept jours, +1,161 point [−0,387 ; +2,611]. Les calendriers rapprochent les durées **en moyenne**, pas fenêtre par fenêtre ; les deux intervalles incluent zéro et le candidat reste sous TWIN. Aucun gain établi, pas de score du prochain symbole.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/widthtransport_d1.py). Relecture des propres coupes identique au token d'origine, invariance des frontières déjà émises à la mutation future et contrôle de la source. Deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/widthtransport_d1.py daily421/a
```
