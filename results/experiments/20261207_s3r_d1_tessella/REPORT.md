# D1-108 · TESSELLA-D1

**53,85 %** en passant aux rangs dans le régime de volatilité, contre **54,52 %** pour TWIN, écart −0,67 point (IC apparié mensuel 95 % [−2,40 ; +1,13] point). Une année devant TWIN. Même conclusion qualitative que H1-182, sans indépendance entre les deux horizons.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN gelé, reconstruit | 54,52 % | 0,247736 |
| Valeurs d'origine et indicatrices de régime | 52,72 % | 0,247537 |
| Rangs globaux et indicatrices | 53,90 % | 0,247354 |
| Rangs relatifs au régime | 53,85 % | 0,247365 |

287 décisions changent sur 1 826 (15,64 % de masse équilibrée), assez en principe pour couvrir les 15,48 points à gagner sur cette cohorte, mais sans amélioration mesurée. L'indice de volatilité ne lit que les 20 rendements clos et ses terciles sont calculés dans chaque TRAIN. Fixtures de séparation par régime, ex æquo et causalité ; TWIN et replay bit à bit. Aucun gain promu, aucune réserve ouverte ni donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_108_TESSELLA.md) · [Code](../../../research/s3r_d1/tessella.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.tessella --out daily108`. Reconstituer auparavant TWIN D1-38.
