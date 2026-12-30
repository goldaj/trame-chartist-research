# H1 — transport natif des barycentres temporels signés

**No-Go.** 20 nouveaux scores, 4 replays (24 évaluations), 18/20 alias exacts de LAST. 0/20 bornes positives contre LAST ou COUNT8, aucun ≥60 %. La famille a également échoué sur J1 et WORLD ; arrêter les variantes de barycentre à ce budget.

[Protocole](PROTOCOL.md) et [code](experiment.py) figés au commit `b2c6e5b8b773f8b98c5317e80012f99f42ca1615`. 16 SHA, TRAIN 4 215, CAL 4 416, deux fenêtres MONITOR 1 335 chacune. Les quatre BA de référence reproduisent exactement [les excursions H1](../20261230_h1_native_contiguous_excursions/REPORT.md), 19 683 fixtures (6 561 mots ×3), 364 préfixes comparés. Deux exécutions identiques, 3,300 et 2,559 s, SHA-256 de la sortie locale `9a213f102a962610562adbb7cd875d402dcf329e6590c46d27e0ce1b882ee0c6`, code `e27640a56a1489a71ccc644b81f04f0388e6328f235bcb95dbcf159c07cf0707`. [Scores agrégés](results.json). Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python experiment.py <H1-JAN-JUN2018> <H1-JUL-SEP2018> <H1-OCT-DEC2018> <H1-AUG-SEP-NOV-DEC2019>` avec fichiers JSON mensuels Bitstamp d'empreintes prévues. Pas de nouvelle collecte.

| Code | Août–septembre 2019 BA % | Novembre–décembre 2019 BA % |
|---|---:|---:|
| LAST | 54,954 | 57,019 |
| COUNT8 | 55,268 | 57,022 |
| CENTRE | 54,954 | 57,019 |
| GAP | 54,954 | 57,019 |
| COUNT-CENTRE | 54,726 | 56,140 |
| SQUARE-CENTRE | 54,954 | 57,019 |
| JOINT | 54,954 | 57,019 |
| ROT | 54,954 | 57,019 |
| REV | 54,954 | 57,019 |
| JOINT-REV | 54,954 | 57,019 |
| CENTRE-LAG7 | 54,954 | 57,019 |
| GAP-LAG7 | 54,954 | 57,019 |

- 9/10 nouveaux bras par fenêtre ont exactement les décisions LAST (55 % /57 % arrondi), malgré 1 209/1 195 codes JOINT différents de CENTRE, support double 1 333/1 335 puis 1 335/1 335. Les centres, distances et poids carrés modifient l'alphabet, pas les prévisions. Le témoin REV renomme les codes, et JOINT-REV également ; pas de témoin indépendant du sens du temps.
- Seul COUNT-CENTRE modifie les décisions : 43 dates par fenêtre, 21R classe 0 / 22D classe 1 puis 16R classe 0 / 27D classe 1. BA 54,726 % et 56,140 % contre LAST 54,954 % et 57,019 %, bornes appariées −0,923 / −1,672 pp. Face à COUNT8, b −1,320 / −1,674 pp. Aucun avantage.
- Plafond maximal libre et avec double support 55,333 % puis 57,245 %, JOINT et son renommage. Même la table rétrospective n'atteint pas 60 % dans ces cellules.
 
Les classes et le temps sont comparés aux témoins aux mêmes origines ; aucun ajustement sur MONITOR, aucune réserve 2022–2026 ouverte, aucune conclusion de rentabilité ou de preuve sur le marché futur.
