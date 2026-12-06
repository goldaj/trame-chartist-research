# H1-98 · ACCEL

**55,463 % contre 55,714 % pour CUT**. Faire interagir l’accélération relative avec la position terminale ne relève pas la direction. Même 43 800 origines, cinq plis annuels 2017–21, embargo de 20 h. 2022–26 fermées.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT | 55,714 % | 0,245642 |
| Additif (position et concentration) | 55,433 % | 0,245790 |
| ACCEL | 55,463 % | 0,245790 |
| Rotation | 55,398 % | 0,245789 |
| Ordre permuté | 55,403 % | 0,245789 |
| Frugal, produit terminal | 55,424 % | 0,245788 |

ACCEL – CUT : −0,252 point, IC mensuel apparié 95 % −0,539 à +0,051 point (2/5 années). ACCEL – additif : +0,030 point (−0,064 à +0,120; 3/5). ACCEL – rotation : +0,065 point (−0,017 à +0,151; 4/5). Aucun des critères conjoints ne passe. Le socle additif fait aussi moins bien que CUT; le candidat n’est pas à retenir.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_98_ACCEL.md) : `bf27cba21b2e4bb2093d00ab4b72dd1b82050d87`. Tests synthétiques : accélération paramétrée, trajectoire plate, conservation du net/variation de l'alphabet, échelle et futur invariants, lacune neutralisée. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.accel --manifest input-manifest.json --out exotic98`. Aucun prix ou cas unitaire publié.

**Suite** : passer d'ajouts géométriques continus à un vocabulaire emboîté et à l'apprentissage de fréquences sur TRAIN, avec lissage et mesures d'occupation plutôt qu'un classement rétrospectif des symboles.
