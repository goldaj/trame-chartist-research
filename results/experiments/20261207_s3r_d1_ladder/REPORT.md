# D1-184 LADDER — l'escalier caché parmi les clôtures

[Protocole](../../../research/s3r_d1/PROTOCOL_184_LADDER.md) · [Code](../../../research/s3r_d1/ladder_d1_184.py) · [Métriques](metrics.json)

Les six champs comparent la longueur relative des plus longues sous-suites strictement croissantes ou décroissantes, par jour et par demi-journée. Les points sautés peuvent appartenir à des contre-mouvements ; les autres restent dans leur ordre d'origine. Même cohorte de 1 826 dates UTC Bitstamp 2017–21 ; référence TWIN strictement identique.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| TWIN | 54,52 % | 0,247736 | 0 |
| LADDER | 54,11 % | 0,247703 | 52 |
| Fréquences de variations adjacentes | 54,16 % | 0,247735 | 58 |
| Intérieurs des demi-journées tournés | 54,51 % | 0,247714 | 45 |

Écart −0,42 point, intervalle apparié mensuel 95 % [−1,14 ; +0,32] point, 2/5 années gagnées contre TWIN. La petite baisse de Brier n'établit pas l'utilité de l'ordre. Seul 2,84 % du poids équilibré est modifié, insuffisant pour atteindre 70 % par cette seule surcouche. Ne pas élargir.

Tests ex aequo, sous-suite intermittente, tendance stricte, échelle et futur ; deux passes exactes pour métriques et prédictions privées. Aucune réserve 2022–26 ni PnL. Rejouer avec le cache épinglé, TWIN38 et `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_d1.ladder_d1_184 --out daily184`.
