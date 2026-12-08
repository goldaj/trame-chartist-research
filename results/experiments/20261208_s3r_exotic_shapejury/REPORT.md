# H1-497 SHAPEJURY — l’unanimité de trois grammaires n’améliore pas CUT

Trois formes récentes, [ordre des plages](../20261208_s3r_exotic_intervalposet/REPORT.md), [transpositions corps–mèches](../20261208_s3r_exotic_transpose/REPORT.md) et [mots clos par annulation](../20261208_s3r_exotic_debtword/REPORT.md), sont comparées aux mêmes heures Bitstamp. Au moins une contredit CUT sur **1 399 des 43 056 heures appariées (3,25 %)**. Elles le contredisent toutes sur **172 heures (0,40 %)**. Les autres heures restent évaluées, avec repli CUT hors du masque commun.

| Règle | Exactitude équilibrée | Corrections / dégradations |
|---|---:|---:|
| CUT | 55,714 % | 0 / 0 |
| Dérogation seulement à l'unanimité | 55,675 % | 77 / 95 |
| Moyenne simple | 55,550 % | 283 / 357 |
| Accord d'hier + majorité aujourd'hui | 55,721 % | 3 / 0 |

L’unanimité perd 0,039 point face à CUT, IC mensuel à 95 % [−0,093 ; +0,012]. Elle atténue nettement la perte de la moyenne simple (+0,125 point [ +0,023 ; +0,229 ]), sans devenir meilleure que le repère. Le témoin retardé n'agit que trois fois et ne montre pas de gain fiable. Pas de nouveau modèle ni de score du prochain symbole.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/shapejury_h1.py). Vecteurs aux dates, seuils et références exactement égaux. Test synthétique de consensus, repli et invariance au futur ; deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/shapejury_h1.py exotic497/a
```
