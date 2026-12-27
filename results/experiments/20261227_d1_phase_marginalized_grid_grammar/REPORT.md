# Grille marginalisée : une distribution sur les tokens

Préenregistrement [`2589e541c0d1016bedb9c1a1e76a79c8baeaf2a7`](https://github.com/goldaj/trame-chartist-research/commit/2589e541c0d1016bedb9c1a1e76a79c8baeaf2a7). 84 ajustements/rejeux (48 replays de parité du lot antérieur, 36 nouveaux), six fenêtres, deux exécutions identiques. Les 48 résultats existants sont reproduits (BA, changements, réparations, dommages). Fixture exhaustive du franchissement sous 1000 phases uniformes sur les mouvements testés PASS. La cible future BTC reste exactement la même ; aucune réserve ouverte.

| Test | N | LAST | HARD1 | MIX1 | HARD10 | MIX10 | HARD100 | MIX100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44.059 | 43.760 | 43.760 | 43.842 | 43.760 | 46.565 | 45.005 |
| 2016 | 366 | 53.068 | 52.747 | 53.068 | 47.885 | 53.462 | 54.707 | 45.421 |
| 2017 | 365 | 46.597 | 46.827 | 46.597 | 46.382 | 46.827 | 46.169 | 46.075 |
| 2018 | 365 | 44.368 | 44.368 | 44.368 | 50.237 | 49.473 | 55.327 | 55.632 |
| 2019 | 365 | 51.005 | 51.005 | 51.005 | 51.587 | 51.005 | 51.866 | 51.005 |
| 2020–21 | 731 | 57.362 | 57.739 | 57.362 | 56.682 | 57.488 | 54.099 | 57.864 |

BA en %.

| TEST | MIX | Tokens mixtes | Masse zéro moyenne % | Bascules vs LAST | Borne gain vs LAST pp | vs phase0 | vs phase0,5 | vs HARD |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | MIX-1 | 0 | 0.822 | 3 | -0.829 | 0.000 | 0.000 | 0.000 |
| 2015 | MIX-10 | 15 | 2.588 | 3 | -0.829 | -0.552 | -1.337 | -1.242 |
| 2015 | MIX-100 | 147 | 21.827 | 15 | -0.466 | -2.168 | -3.088 | -4.314 |
| 2016 | MIX-1 | 2 | 0.067 | 0 | 0.000 | 0.000 | 0.000 | 0.000 |
| 2016 | MIX-10 | 30 | 3.886 | 4 | -0.382 | -0.948 | -0.922 | 1.076 |
| 2016 | MIX-100 | 214 | 32.697 | 182 | -12.174 | -12.248 | -3.148 | -13.177 |
| 2017 | MIX-1 | 1 | 0.110 | 0 | 0.000 | 0.000 | -0.641 | -0.641 |
| 2017 | MIX-10 | 10 | 1.137 | 1 | 0.000 | 0.000 | 0.000 | -0.457 |
| 2017 | MIX-100 | 95 | 13.927 | 15 | -2.146 | -5.936 | -2.550 | -2.871 |
| 2018 | MIX-1 | 1 | 0.052 | 0 | 0.000 | 0.000 | 0.000 | 0.000 |
| 2018 | MIX-10 | 7 | 0.913 | 178 | 1.790 | -8.643 | 0.000 | -2.845 |
| 2018 | MIX-100 | 114 | 16.552 | 365 | 5.103 | -1.430 | 4.332 | -2.096 |
| 2019 | MIX-1 | 1 | 0.032 | 0 | 0.000 | 0.000 | 0.000 | 0.000 |
| 2019 | MIX-10 | 11 | 1.264 | 0 | 0.000 | -0.802 | -1.219 | -1.485 |
| 2019 | MIX-100 | 141 | 21.239 | 0 | 0.000 | -1.947 | -2.623 | -4.993 |
| 2020–21 | MIX-1 | 4 | 0.216 | 0 | 0.000 | -0.744 | 0.000 | -0.744 |
| 2020–21 | MIX-10 | 21 | 1.515 | 1 | 0.000 | -0.351 | -1.056 | 0.005 |
| 2020–21 | MIX-100 | 215 | 14.993 | 4 | 0.133 | 0.142 | 0.134 | 1.613 |

**Lecture utile :** la représentation par distribution est véritablement différente, mais une activation du token ne signifie pas changement de décision. En 2020/21 MIX100 compte 215 tokens mixtes et une masse zéro moyenne 14,993 %, alors que seules quatre décisions changent, toutes correctes. BA 57,864 % vs LAST 57,362 %, borne +0,133 pp ; le même bras bat aussi les deux phases et HARD100 avec borne positive. Mais MIX100 fait 45,421 % contre 53,068 % en 2016, puis en 2018 inverse les 365 décisions de LAST (55,632 % vs 44,368 %, témoin initial fragile), 2019 exactement LAST. Le gain récent ne se transporte donc pas sur les six fenêtres, et ses quatre réparations ne justifient pas de choisir g=100 après test. MIX1 récent retrouve exactement LAST, contrairement à un cas favorable de phase fixe ; MIX10 ne change qu'une décision avec borne nulle.

Résultat méthodologique : intégrer une phase locale plutôt que la choisir après observation est une grammaire cohérente et invariante à l'origine arbitraire du maillage. Le bénéfice de cette invariance n'est pas automatiquement prédictif ; aucun 60 % confirmé, pas de promotion. Source Bitstamp D1 bornée 2012–21, code et agrégats seulement ; TWIN non apparié. Reproduction `node runner.js <CSV borné exact>`.
