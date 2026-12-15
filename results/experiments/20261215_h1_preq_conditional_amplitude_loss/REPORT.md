# H1 : apprendre directement l’amplitude ne change presque pas le verdict

[Protocole](PROTOCOL.md) · [rejeu](check.py) · [métriques](metrics.json) · [scripts amont et cohortes](../20261215_h1_preq_cut_factorization/REPORT.md). Deux cohortes de 17 520 h, mêmes probabilités CUT. À chaque clôture, la mise à jour conditionnelle ne touche que les deux classes d’amplitude du signe qui vient d’être observé. À la prochaine prévision, les deux signes restent hypothétiques.

| Cohorte / grammaire | Top-1 complet factorisé | Top-1 amplitude seule | Log-loss complet → amplitude seule |
|---|---:|---:|---:|
| 2018–19 / Mouvement | 43,26 % | 43,26 % | 1,21624 → 1,21569 |
| 2018–19 / Récurrence | 43,19 % | 43,25 % | 1,21657 → 1,21597 |
| 2020–21 / Mouvement | 36,14 % | 36,08 % | 1,30777 → 1,30798 |
| 2020–21 / Récurrence | 36,34 % | 36,26 % | 1,30880 → 1,30901 |

Pour Mouvement 2018–19, le gain de log-loss **0,00055** [0,00018 ; 0,00098] est mesurable sur ce lot mais minime ; le top-1 est exactement à égalité et le résultat probabiliste s’inverse légèrement sur la cohorte récente. Le pas est commun aux tokens, mais la perte conditionnelle amortit chaque visite selon le signe au lieu de mettre à jour les quatre colonnes ensemble. Ce n’est donc pas une preuve d’une différence intrinsèque de capacité entre objectifs. La décision directionnelle CUT reste rigoureusement inchangée. Aucun avantage stable pour remplacer l’apprentissage complet, aucun test de délai ni accès à la réserve 2022–26.
