# H+1 — L’ordre des pics exclusifs mouvement/volume n’aide pas CUT

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Bilan + intersection des pics | 56,686 % | 53,376 % |
| + premier pic exclusif | 56,220 % | 53,347 % |
| Témoin rotation de quatre heures | 56,496 % | 53,020 % |

Le témoin change le code d'ordre dans 4 508 et 4 685 des 8 760 heures de chaque année, sans changer l'intersection. L’ordre réel bat le témoin en 2021 seulement et n'améliore ni le score du token moins riche ni CUT. Face à CUT : 441 corrections et 495 dégradations puis 774 et 816. Le Brier se détériore sur les deux lots (+0,000797 et +0,000972 ; IC de gain dans result.json). Pas de promotion. Ceci n'exclut pas une source de volume réellement différente.

Rejouer depuis la racine des données gelées : `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py parent.py loader.py` en ajustant les chemins. Empreinte du pack H1 ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546, parents vérifiés dans le code. Fixture ordre et test causal du parent passés. 26 279 origines d'initialisation, 8 760 actives par lot, réserve fermée, aucune décision de marché.