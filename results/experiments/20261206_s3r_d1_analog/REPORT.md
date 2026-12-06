# D1-28 · ANALOG : les formes voisines n'établissent pas de gain
[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/adc9bd54ee6c3eb28b59c64de35a57239de729d6/research/s3r_d1/PROTOCOL_28_ANALOG.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/analog.py). 1 826 clôtures cibles 2017–21 ; même TWIN additif et même seuil, réserves intactes.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54,52 % | 0.24774 |
| analog | 50,44 % | 0.25066 |
| compass | 53,52 % | 0.24812 |
| constant | 50,00 % | 0.24883 |
| daily | 52,29 % | 0.24793 |
| direct | 49,39 % | 0.25758 |
| lean | 50,86 % | 0.25430 |
| rich | 50,93 % | 0.24859 |
| shift | 48,87 % | 0.25141 |
| sorted | 49,76 % | 0.25060 |

**50,44 % contre 54,52 %** pour TWIN additif (-4,08 point ; IC apparié mensuel 95 % -6,81 à -1,28 point). Le témoin sans ordre fait 49,76 %, celui avec labels décalés 48,87 %. Le vote des voisins non mélangé fait 49,39 %. Le bras principal gagne 1/5 années face à TWIN. Aucun gain attribuable selon le critère commun aux trois contrastes verrouillés.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Tests synthétiques pour la géométrie, l'échelle, les égalités, l'indépendance vis-à-vis des étiquettes SCORE ; héritage du contrôle causal TWIN. Une première tentative s'est arrêtée à l'assemblage (bras des voisins non appelés) sans résultat ; câblage corrigé sans changer le protocole. Les deux exécutions complètes ont donné les mêmes agrégats et sorties privées. Rejouer avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.analog --data input --out daily28`. Aucune valeur par date publiée.
