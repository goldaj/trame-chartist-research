# H1-167 · ACCELERANDO

**L'accélération des battements de prix ne change pas la qualité de CUT.** Sur 43 800 origines, **55,716 %** contre **55,714 %** (+0,002 point ; IC apparié mensuel 95 % [−0,069 ; +0,070]). Trois années devant CUT et 343 décisions modifiées. Le témoin à impulsions permutées atteint 55,677 % ; la densité et l'espacement moyen donnent 55,703 %. Brier du candidat 0,245640 contre 0,245642 pour CUT.

La fixture distingue accélération et ralentissement à nombre d'impulsions et espacement moyen constants. Fixtures d'échelle, prix futurs et trou de jointure, reproduction de CUT et replay bit à bit. Aucun gain promu, aucune réserve ni détail individuel publié.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_167_ACCELERANDO.md) · [Code](../../../research/s3r_exotic/accelerando.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.accelerando --manifest input-manifest.json --out exotic167`. Reconstituer auparavant CUT H1-54.
