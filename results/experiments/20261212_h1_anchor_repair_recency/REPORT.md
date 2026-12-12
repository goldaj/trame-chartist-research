# H+1 — Le bilan récent des réparations ne sait pas choisir

[Protocole](PROTOCOL.md) cdfc563. Mêmes empreintes et helper que [l'oracle apparié](../20261212_valid_anchor_pair_oracle/REPORT.md). Rejouer depuis la racine des archives, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py`, chemins adaptés. Fixture : modifier la vérité après la coupure de disponibilité ne change pas le bilan. Tampon d'une heure avant crédit de la vérité, aucune interpolation de trou.

| Année de cible (8 760 cas chacune) | CUT | 7 j frais | 7 j retardés | 28 j frais | 28 j retardés |
|---|---:|---:|---:|---:|---:|
| 2020 | 56,830 % | 56,318 % | 56,309 % | 56,791 % | 56,710 % |
| 2021 | 53,807 % | 53,396 % | 53,373 % | 53,706 % | 53,486 % |

Le primaire à sept jours dégrade 247 décisions pour 202 réparations en 2020, 349 pour 313 en 2021. À 28 jours : 88 pour 85, puis 293 pour 284. Les quatre intervalles mensuels des bras frais incluent zéro et tous leurs points restent sous CUT. La période 2020 est la cohorte CUT de 8 760 heures et non toute l'année bissextile. Ne pas sélectionner une autre longueur sur ces deux résultats. Test de réaction à des erreurs observées, pas un verdict sur la complémentarité d'une source indépendante. Réserve fermée.
