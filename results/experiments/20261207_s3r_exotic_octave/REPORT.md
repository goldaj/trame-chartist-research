# H1-187 · OCTAVE

**55,699 %** avec la lecture d'amplitudes par octaves contre **55,714 %** pour CUT ; écart −0,016 point (IC apparié mensuel 95 % [−0,109 ; +0,077] point). Trois années devant CUT, une devant chacun des autres témoins. Le témoin à paires tournées atteint 55,751 %, score ponctuel qui ne démontre ni l'effet de l'analogie musicale ni un gain sur CUT.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé, reconstruit | 55,714 % | 0,245642 |
| Ratios périodiques à un facteur deux près | 55,699 % | 0,245621 |
| Proximité non périodique | 55,737 % | 0,245643 |
| Paires réappariées | 55,751 % | 0,245635 |

376 décisions modifiées (0,86 % de masse équilibrée), trop peu pour combler les 4,286 points jusqu'à 60 % sur cette cohorte, même toutes corrigées. Le code confirme qu'un facteur 2 ou 4 entre deux amplitudes donne le même poids maximal, ce que le témoin non périodique ne fait pas. Silence, signes, échelle et avenir vérifiés. CUT et replay bit à bit. Aucun score confirmatoire, aucune période réservée ouverte, aucune donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_187_OCTAVE.md) · [Code](../../../research/s3r_exotic/octave.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.octave --manifest input-manifest.json --out exotic187`. Reconstituer auparavant CUT H1-54.
