# D1-85 · GAPMORPH

**Compter les trous entre impulsions dans la journée ne bat pas TWIN pour prévoir le signe du jour suivant.** Sur 1 826 clôtures, 54,11 % contre 54,52 %, soit −0,42 point (IC apparié mensuel 95 % [−1,28 ; +0,35]). Une seule année devant TWIN, 54 décisions changent. Le Brier baisse de 0,000027 en descriptif, sans changement de référence.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN | 54,52 % | 0,247736 |
| Interstices 1 h et 3 h, par sens | 54,11 % | 0,247709 |
| Morphologie, positions permutées | 54,24 % | 0,247739 |
| Densité d'impulsions et carrés | 54,29 % | 0,247743 |

L'ordre n'améliore pas les décisions face aux témoins. Fixtures : bords, longueurs exactes, deux ordres du même multiensemble, mise à l'échelle et mutation future. La reconstruction TWIN et la réexécution des agrégats et sorties privées sont identiques bit à bit. Aucun gain promu, aucune réserve ouverte ni donnée par origine publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_85_GAPMORPH.md) · [Code](../../../research/s3r_d1/gapmorph.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.gapmorph --out daily85`. Reconstituer auparavant TWIN D1-38.
