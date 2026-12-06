# H1-161 · LIQUIDCLOCK

**Les quarts de volume ne battent pas non plus CUT en H1.** Les 43 800 origines sont raccordées à la minute selon la règle gelée. Le candidat obtient **55,661 % contre 55,714 %** (−0,053 point ; IC mensuel apparié 95 % [−0,102 ; −0,003]). Une année devant CUT et 115 décisions modifiées. Le Brier est quasiment inchangé; aucun candidat promu.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé, reconstruit | 55,714 % | 0,245642 |
| Quarts de volume | 55,661 % | 0,245640 |
| Poids décalés circulairement | 55,670 % | 0,245643 |
| Quarts de temps uniforme | 55,680 % | 0,245643 |

La segmentation attend la fin de l'heure pour connaître le volume total; aucune minute de l'heure à prédire n'entre dans le calcul. Fixtures impulsion, poids uniformes, repli sans volume, unités, mutation future et trou de provenance. La comparaison à D1-86 ne constitue pas un test hors période. Replay bit à bit, aucune réserve ni détail individuel publié.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_161_LIQUIDCLOCK.md) · [Code](../../../research/s3r_exotic/liquidclock.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.liquidclock --manifest input-manifest.json --out exotic161`. Reconstituer auparavant CUT H1-54; réutilise l'horloge de D1-86.
