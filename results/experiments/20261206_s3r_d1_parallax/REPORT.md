# D1-32 · PARALLAX : une tendance projetée ne bat pas le niveau horizontal

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/bec07588e2944908ecfeb84b6ea19d57c4734e2b/research/s3r_d1/PROTOCOL_32_PARALLAX.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/parallax.py). 1 826 clôtures cibles 2017–21 ; mêmes TWIN et seuils, aucune réserve ouverte.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| flat | 53.56 % | 0.24736 |
| lean | 52.17 % | 0.24792 |
| parallax | 52.56 % | 0.24803 |
| reverse | 53.55 % | 0.24747 |

**52,56 % contre 54,52 %** pour TWIN additif (−1,97 point ; IC apparié mensuel 95 % −4,04 à +0,18 point). La droite projetée n'est meilleure qu'une année face à TWIN. Les deux témoins — droite horizontale et tendance inversée — font chacun 53,55–53,56 %. Le bras à 14 jours seul fait 52,17 %. Aucun critère ne passe ; la pente extrapolée n'apporte pas de valeur directionnelle démontrable ici. Les résidus quasi identiques sont égalisés à 12 décimales de log-prix avant le rang pour éviter qu'un changement d'unité crée un signe flottant.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures pour droite parfaite, fenêtre trouée, échelle et causalité. Deux exécutions identiques. Rejouer avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.parallax --data input --out daily32`. Aucune prévision individuelle publiée.
