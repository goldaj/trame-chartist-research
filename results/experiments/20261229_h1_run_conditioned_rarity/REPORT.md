# Rareté des runs conditionnelle au compte et dernier signe (H+1)

Protocole préenregistré avant calcul. TRAIN 4215 origines ; 4416 non utilisées ; 16 SHA, 4096 mots exhaustifs vérifiés, 364 contrôles de préfixe. Deux replays identiques (SHA-256 metrics: 0339ff19ca601da8aeed86ea7a4868dd3a3ce657864d3b8ec94da1b555e1cefe).

## 2019AugSep (1335 origines)

| Bras | BA % | Δ LAST pp | borne inf. pp | réparations | dommages | borne vs COUNT | borne vs ROT-RUN | borne vs ROT-RARE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 54.954 | 0.000 | 0.000 | 0 | 0 | 0.000 | -1.768 | -0.886 |
| COUNT | 54.954 | 0.000 | 0.000 | 0 | 0 | 0.000 | -1.768 | -0.886 |
| RUN | 51.455 | -3.499 | -6.870 | 313 | 364 | -6.870 | -6.917 | -6.633 |
| RARE | 48.343 | -6.611 | -9.666 | 265 | 349 | -9.666 | -9.619 | -9.509 |
| COUNT-RUN | 53.723 | -1.231 | -2.846 | 75 | 93 | -2.846 | -2.883 | -2.656 |
| COUNT-RARE | 54.024 | -0.930 | -1.869 | 36 | 49 | -1.869 | -2.638 | -1.916 |
| ROT-RUN | 54.903 | -0.051 | -1.753 | 105 | 107 | -1.753 | 0.000 | -1.260 |
| ROT-RARE | 54.755 | -0.199 | -1.293 | 48 | 49 | -1.293 | -1.679 | 0.000 |

Oracle union a posteriori 91.112 %, 484 réparations supplémentaires non sélectionnées causalement.

## 2019NovDec (1335 origines)

| Bras | BA % | Δ LAST pp | borne inf. pp | réparations | dommages | borne vs COUNT | borne vs ROT-RUN | borne vs ROT-RARE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.019 | 0.000 | 0.000 | 0 | 0 | -0.309 | -0.167 | -0.052 |
| COUNT | 57.098 | 0.079 | -0.145 | 2 | 1 | 0.000 | -0.054 | 0.096 |
| RUN | 50.198 | -6.821 | -9.603 | 296 | 388 | -9.656 | -8.209 | -8.746 |
| RARE | 50.439 | -6.581 | -9.641 | 277 | 363 | -9.732 | -8.542 | -8.685 |
| COUNT-RUN | 55.220 | -1.800 | -3.379 | 82 | 107 | -3.409 | -1.936 | -2.374 |
| COUNT-RARE | 56.225 | -0.795 | -2.059 | 40 | 51 | -2.090 | -1.201 | -1.178 |
| ROT-RUN | 55.620 | -1.399 | -2.947 | 76 | 95 | -2.966 | 0.000 | -1.438 |
| ROT-RARE | 56.079 | -0.940 | -2.000 | 35 | 47 | -2.038 | -0.550 | 0.000 |

Oracle union a posteriori 92.276 %, 471 réparations supplémentaires non sélectionnées causalement.

## Conclusion

La rareté exacte distingue les mots de mêmes marges, mais ne transporte pas un gain directionnel. COUNT-RARE réduit les dommages par rapport à COUNT-RUN, sans dépasser LAST, COUNT ni les rotations de manière robuste. Le témoin préserve le compte et le dernier signe, pas les runs ; il ne teste pas toutes les permutations. L'oracle de plusieurs bras ne démontre aucun signal. Aucun bras promu. Prochaine expérience : chaînes ternaires d'ordre joint range/volume à marges contrôlées. Réserve 2022–26 fermée et objectif 60 % non confirmé.
