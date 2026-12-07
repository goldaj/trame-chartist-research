# D1-178 ANTIPODE — analogies et images miroir

[Protocole](../../../research/s3r_d1/PROTOCOL_178_ANTIPODE.md) · [Code](../../../research/s3r_d1/antipode_d1_178.py) · [Métriques](metrics.json)

Huit cosinus signés décrivent si les rendements horaires de la journée achevée imitent ou inversent les deux demi-journées d'un jour antérieur (−1, −2, −4 et −8 jours), indépendamment de l'amplitude. 1 826 dates Bitstamp UTC 2017–21 ; même cible, mêmes cinq plis et même TWIN que la référence gelée.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| TWIN | 54,52 % | 0,247736 | 0 |
| ANTIPODE | 53,27 % | 0,247827 | 173 |
| Rotation de six heures | 53,08 % | 0,247809 | 234 |
| Forme grossière par blocs de trois heures | 53,49 % | 0,248070 | 267 |

Écart −1,25 point, bootstrap mensuel apparié 95 % [−2,82 ; +0,24] points. Aucune des cinq années devant TWIN, quatre devant le témoin pivoté mais borne simultanée négative contre les trois témoins. Ne pas élargir. Les décisions changées portent 9,42 % du poids équilibré ; même toutes corrigées sans nouvelle erreur, elles ne suffiraient pas à atteindre 70 % à elles seules.

Tests : miroir −1, amplitude ×3 +1, nul 0, changements du futur et d'unité sans effet, trou rejeté, identité stricte de TWIN. Deux passes exactes pour métriques et prédictions privées. Aucune réserve 2022–26 ni PnL.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_d1.antipode_d1_178 --out daily178` avec le cache épinglé et la référence du cycle 38.
