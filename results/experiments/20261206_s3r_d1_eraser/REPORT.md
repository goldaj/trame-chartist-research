# D1-87 · ERASER

**Mesurer l'influence de chaque clôture sur la pente ne bat pas TWIN.** Sur 1 826 clôtures, 54,16 % contre 54,52 %, soit −0,36 point (IC apparié mensuel 95 % [−2,40 ; +1,58]). Deux années devant TWIN, 272 décisions changent. Une lecture linéaire sans retrait est légèrement meilleure en précision comme en Brier.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN | 54,52 % | 0,247736 |
| Influences par retrait d'une clôture | 54,16 % | 0,247115 |
| Retours décalés circulairement | 53,63 % | 0,247275 |
| Pente et résidus ordinaires | 54,19 % | 0,247100 |

Les pentes recalculées gardent les dates originales. Une trajectoire affine n'est pas modifiée par retrait ; un sommet isolé affecte différemment la pente selon sa date. Fixtures d'échelle et mutation future, TWIN et replay bit à bit. Aucun gain promu, aucune réserve ouverte ni donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_87_ERASER.md) · [Code](../../../research/s3r_d1/eraser.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.eraser --out daily87`. Reconstituer auparavant TWIN D1-38.
