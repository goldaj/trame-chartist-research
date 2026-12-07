# D1-109 · TREMOR

**53,98 %** avec la vibration locale de la courbe, contre **54,52 %** pour TWIN, écart −0,54 point (IC apparié mensuel 95 % [−1,38 ; +0,28]). Une année devant TWIN, quatre devant chacun des témoins spécifiques, mais leurs intervalles d'écart appariés recouvrent aussi zéro.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN gelé, reconstruit | 54,52 % | 0,247736 |
| TREMOR | 53,98 % | 0,247815 |
| Chronologie tournée | 53,77 % | 0,247683 |
| Corde sans courbure | 53,24 % | 0,247879 |

67 décisions changent sur 1 826 (3,68 % de masse équilibrée), trop peu pour combler les 15,48 points à gagner sur cette cohorte, même toutes corrigées. Les fixtures séparent oscillation et log-prix affine et vérifient série plate, unités et futur. TWIN et replay bit à bit. Aucun gain promu, aucune réserve ni sortie individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_109_TREMOR.md) · [Code](../../../research/s3r_d1/tremor.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.tremor --out daily109`. Reconstituer auparavant TWIN D1-38.
