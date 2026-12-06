# H1-110 · COALITION : quatre angles de lecture ne dépassent pas CUT

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/bc4a9bda5ee3fbca6265a05c2bb5448118373849/research/s3r_exotic/PROTOCOL_110_COALITION.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/coalition.py). 43 800 origines de 2017–21 ; mêmes cibles et seuils ; aucune réestimation sur SCORE. L'ensemble moyen utilise quatre représentations contrastées, moitié proportionnelle dans le bras halfcut seulement.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| cairn | 55.7040 % | 0.2454612 |
| control | 55.4955 % | 0.2455153 |
| cut | 55.7143 % | 0.2456420 |
| halfcut | 55.7317 % | 0.2455527 |
| lattice | 55.7290 % | 0.2455535 |
| lean | 55.6081 % | 0.2456099 |
| mean | 55.7019 % | 0.2455146 |
| pivot | 55.5427 % | 0.2455992 |
| vote | 55.6964 % | — |

**55,7019 % contre 55,7143 %** pour CUT (−0,012 point, IC mensuel 95 % -0.135 à 0.106 point). Le résultat ne tient pas face à CUT ; donner la moitié des voix à CUT fait 55,7317 % (descriptif). Le vote à quatre ne gagne pas non plus. Les quatre membres ne sont pas indépendants : entre 2.34 % et 5.78 % des décisions diffèrent entre deux membres. Diversifier les angles ne suffit pas lorsqu'ils conservent l'essentiel des mêmes signaux et de leurs erreurs.

CPU NumPy 2.3.5, empreintes des quatre sorties sources et résultats par pli. Tests d'égalité, de seuil et d'identité des repères communs. Deux exécutions donnent les mêmes agrégats octet pour octet. Reconstituer les quatre sorties privées via les protocoles épinglés, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.coalition --out exotic110`. Aucune réserve ni valeur par cas publiée.
