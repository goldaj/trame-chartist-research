# H1 — L’ordre des clauses corps–raccords ne bat pas le témoin de l’heure précédente

Sur **43 800 origines** (43 055 ajustées), les répétitions ferment 184 864 clauses sur le découpage réel contre 184 866 avec les coupes de l’heure précédente. Dans les deux bras, 43 042 fenêtres ajustées ont au moins une terminaison. Le nombre de clôtures est donc pratiquement apparié, sans imposer leur distribution de durées fenêtre par fenêtre.

| Bras | Précision équilibrée | Brier | Corrections / dégradations vs CUT |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | — |
| Corps, raccords et produits par rang, sans clauses | 55,496 % | 0,245984 | 829 / 927 |
| Clauses de l’heure précédente | 55,518 % | 0,246057 | 997 / 1 087 |
| Clauses réelles | **55,431 %** | 0,246021 | 884 / 1 010 |

Le modèle réel change **1 268 décisions** face au témoin à cadence comparable, sans l’améliorer (−0,087 point, IC mensuel apparié [−0,239 ; +0,060]). Il fait moins bien que CUT (−0,283 point [−0,485 ; −0,098]) sur ce lot exploratoire. La grammaire n’est pas une source indépendante et n’améliore pas les mêmes variables sans clauses. Aucun test de disponibilité, pas de retouche après résultat.

[Protocole préalable](PROTOCOL.md) · [Code](run.py). Deux replays exacts. Vérifications : référence par empreinte, chronologie avant 2022, reconstruction des rendements entre clôtures, neutralité et non-réutilisation du symbole fermant. Aucun prix ou score individuel publié.
