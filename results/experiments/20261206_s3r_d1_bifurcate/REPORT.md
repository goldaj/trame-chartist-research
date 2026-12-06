# D1-91 · BIFURCATE

**Quatre prototypes changent 309 décisions mais ne battent pas TWIN en pratique.** Sur 1 826 clôtures : **54,537 %** contre **54,521 %**, soit +0,016 point (IC apparié mensuel 95 % [−1,81 ; +1,91]), seulement deux années gagnantes. Brier moins bon que TWIN et que les deux témoins.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN additif | 54,521 % | 0,247736 |
| Quatre prototypes, direction × amplitude | 54,537 % | 0,249281 |
| Amplitudes permutées dans chaque sens | 53,741 % | 0,248638 |
| Deux prototypes, direction seule | 53,223 % | 0,248809 |

La taille de variation sert uniquement d'étiquette auxiliaire TRAIN ; la direction n'est pas redéfinie. La fixture montre une collision du décodeur binaire que le décodeur à quatre classes résout et vérifie que modifier les étiquettes de score ne change pas la prévision. TWIN et replay bit à bit. Aucun gain promu, aucune réserve ni donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_91_BIFURCATE.md) · [Code](../../../research/s3r_d1/bifurcate.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.bifurcate --out daily91`. Reconstituer auparavant TWIN D1-38.
