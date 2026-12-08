# D1-524 · INDUSTRYDAYAUDIT

Audit sans fit du [pilote D1-522](../20261208_s3r_d1_industryday/REPORT.md), toutes les origines vérifiées, 258 jours sur 43 annonces.

| Jours écoulés depuis première origine admissible | Croisement vs TWIN (points BA) | Réparées / dégradées | Δ Brier |
|---|---:|---:|---:|
| 0–1 | −2,778 | 11 / 13 | +0,003141 |
| 2–3 | +8,136 | 13 / 6 | −0,000109 |
| 4–5 | +0,572 | 12 / 12 | −0,000319 |

Le croisement vs TWIN change 67 décisions, 36 réparations et 31 dégradations, sur 34 annonces. Le gain de précision équilibrée reste positif au retrait d’une annonce (de +0,787 à +3,571 points) mais dépend des périodes : +9,211 points en 2019, −0,941 en 2018 sur la partie ajustée, +0,238 en 2020 et −0,370 en 2021. Face à l’additif, **trois réparations et une dégradation** sur quatre annonces ; hors 2020, un seul changement. Le Brier est plus mauvais que TWIN au total, surtout sur les deux premiers jours. La cohorte exploratoire et la concentration temporelle n’autorisent pas à sélectionner les jours 2–3 comme nouveau réglage.

Deux audits identiques et alignement exact avec TWIN. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.industrydayaudit_d1` après replay de D1-522. Réserve fermée. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/industrydayaudit_d1.py)
