# D1-86 · PRIVATECLOCK

**Découper le jour en quarts de volume ne fait pas mieux que TWIN.** Sur 1 826 clôtures, 54,47 % contre 54,52 %, soit −0,05 point (IC apparié mensuel 95 % [−0,90 ; +0,80]). Deux années devant TWIN, 54 décisions changent. Le faible gain descriptif en Brier est plus marqué lorsque les poids sont décalés de sept heures.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN | 54,52 % | 0,247736 |
| Quarts de volume | 54,47 % | 0,247698 |
| Poids décalés circulairement | 54,27 % | 0,247653 |
| Quarts de temps uniforme | 54,04 % | 0,247780 |

Les quarts de volume ne sont calculables qu'une fois le jour terminé; aucun volume futur ne contribue à la prévision. Fixtures : impulsion, poids uniformes, repli sans volume, unités et mutation future. La reconstruction TWIN et la réexécution des agrégats et sorties privées sont identiques bit à bit. Aucun gain promu, aucune réserve ouverte ni donnée par origine publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_86_PRIVATECLOCK.md) · [Code](../../../research/s3r_d1/privateclock.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.privateclock --out daily86`. Reconstituer auparavant TWIN D1-38.
