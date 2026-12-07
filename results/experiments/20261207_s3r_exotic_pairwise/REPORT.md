# H1-262 PAIRWISE — duels hausse/non-hausse au lieu d'erreurs ponctuelles

[Protocole](../../../research/s3r_exotic/PROTOCOL_262_PAIRWISE.md) · [Code](../../../research/s3r_exotic/pairwise_h1_262.py) · [Métriques](metrics.json)

Cinq champs fixes de marges CUT/HOUR/WHOLE et interactions. Comparaison du décodage résiduel par paires interclasses (solution par moments de classe) avec un décodage ordinaire et le même décodage pondéré pour équilibrer les classes. Cohorte de 43 800 origines Bitstamp H1 2017–21 ; 43 056 ajustées.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| CUT22 | 55,714 % | 0,245642 | 0 |
| Duels interclasses | 55,546 % | 0,246302 | 1 295 |
| Résidu ordinaire | 55,666 % | 0,245617 | 529 |
| Résidu équilibré | 55,671 % | 0,245618 | 548 |

Écart −0,169 point contre CUT, intervalle 95 % apparié [−0,337 ; −0,008] point, 25 mois gagnés sur 59. Les duels modifient bien davantage de décisions, mais se classent derniers ici en BA et Brier. L'objectif pairwise n'est pas directement la métrique de décision à seuil fixé. Ne pas élargir sans meilleure hypothèse sur le couplage score/seuil.

Calcul en moments identique aux paires explicites sur fixture ; labels TEST sans effet et fallback vérifiés. Deux passages identiques pour les métriques et prédictions privées. Aucune réserve ni PnL. Rejouer avec CUT54 et `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.pairwise_h1_262 --out exotic262`.
