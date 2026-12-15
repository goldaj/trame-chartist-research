# VALID : en 2020, le Brier s’améliore surtout sans changer de direction

Le replay D1 des intervalles reproduit le tronc et la grammaire à l’identique, coefficients vérifiés. En 2020 les deux donnent la même précision équilibrée (60,095 %), mais la grammaire rend de meilleures probabilités sur ce lot. **93,7 % du gain de Brier** vient de jours où les deux modèles prédisent déjà le même sens. Les 20 bascules font 10 corrections et 10 dégradations ; elles n’expliquent pas le franchissement ponctuel de 60 %.

| Année | Contribution au gain Brier, même sens | Contribution, changement de sens | Gain total (positif = amélioration) |
|---|---:|---:|---:|
| 2019 | −0,002400 | −0,000088 | −0,002489 |
| 2020 | +0,000895 | +0,000060 | +0,000955 |
| 2021 | −0,000616 | +0,000238 | −0,000379 |

Le bootstrap apparié mensuel du gain Brier 2020 donne [−0,000003 ; +0,001736], donc pas de gain robuste. En 2021, les 35 bascules font 20 réparations et 15 dégradations face au tronc ; 7/512 témoins de même budget égalent ou dépassent ce gain directionnel. Ce diagnostic n’est pas indépendant : la grammaire est connue, et **même avec ces bascules on reste à 54,08 %, sous TWIN (55,70 %)**. Le témoin budgétaire utilise les effectifs observés par mois et classe du tronc ; il ne constitue pas un déclencheur temps réel.

Pour l’oracle libre qui connaît les réponses, tronc+grammaire culmine à 61,51 / 62,81 / 58,19 % en 2019 / 2020 / 2021. Avec TWIN : 62,89 / 62,81 / 62,28 %. Face à TWIN, la grammaire ajoute 25 / 9 / 12 corrections que le tronc ne propose pas, le tronc en ajoute 5 / 3 / 3. **Diversité mesurable, mais pas de règle causale vérifiée pour retenir ces corrections.**

[Protocole](PROTOCOL.md), [code de replay](check.py), [métriques](metrics.json). Avec les entrées gelées du D1 intervalles : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py`. Aucune réserve ni sortie individuelle.
