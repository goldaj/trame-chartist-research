# D1-41 · LASTPRINT-D1 : le lissage du dernier prix fait perdre du score

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/8c7209cada9bffcee8396002120f3d82851acdc4/research/s3r_d1/PROTOCOL_41_LASTPRINT_D1.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/lastprint_d1.py). 1 826 clôtures cibles 2017–21 ; mêmes TWIN et seuils, aucune réserve ouverte.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| laggap | 52.83 % | 0.24810 |
| lastprint | 52.79 % | 0.24808 |
| median3 | 52.83 % | 0.24810 |
| median6 | 51.73 % | 0.24837 |

**52,83 %** en remplaçant le dernier prix par la médiane des trois heures, contre **54,52 %** pour TWIN complet. Réintroduire l'écart signé ne restitue pas la perte (**52,79 %**). La médiane de six heures fait 51,73 %. L'effet de lissage est cohérent avec la sensibilité à la fin de journée, mais le seul écart normalisé n'explique pas le score manquant. Les versions lissées ne prédisent pas plus tôt, puisque leurs fenêtres incluent le dernier prix réellement disponible.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures pour échelle, trou réel, causalité et équivalence de largeur un ; deux exécutions identiques, TWIN complet égal bit à bit à D1-40. Une première fixture a décelé une différence flottante de l'ordre de 10⁻¹⁵ entre différence des logs et log du ratio ; opérateur remis à celui de TWIN avant lecture de la série. Rejouer TAIL-D1-40, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.lastprint_d1 --data input --out daily41`. Aucune réserve ni valeur par date publiée.
