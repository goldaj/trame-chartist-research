# TRAME J+1 : frontières adaptatives par écart à la droite

**Mieux que les frontières fixes, pas mieux que TWIN.** Sur 731 jours appariés, l'arbre adaptatif donne **54,481 %** de BA, contre **52,573 %** pour quatre pièces fixes, **53,908 %** avec permutation, **55,909 %** pour les seules mesures statiques et **56,317 %** pour TWIN. Écart à TWIN : −1,835 point, IC 95 % apparié [−4,595 ; +0,840]. La légère avance sur le témoin permuté ne se maintient pas en 2021.

| Variante | 2020 | 2021 | Réparées / introduites contre TWIN |
|---|---:|---:|---:|
| TWIN | 56,652 % | 55,698 % | — |
| Statiques | 55,849 % | 56,219 % | 48 / 53 |
| Frontières adaptatives | 55,981 % | 52,970 % | 47 / 62 |
| Frontières fixes | 55,224 % | 50,215 % | 50 / 80 |
| Adaptatif permuté | 54,559 % | 53,664 % | 65 / 83 |

Les termes de forme ne justifient pas de modifier la référence. Le résultat concerne les frontières déterminées après clôture du bloc, pas une segmentation en direct au milieu de ce bloc. 1 092 dates TRAIN, 731 MONITOR, labels vérifiés, réserve 2022–26 fermée.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive-bitstamp> <daily39.npz>`. [Protocole](PROTOCOL.md), [code](run.py), [métriques](metrics.json). Empreintes avant calcul : protocole `df2cf7694b69e7e1469840de8740874d18605ba6da7b8f9aa533a7f561d3ca9d` ; code `f9b04bfa7fcb58572f93a4e01faabbfcd83a2e8abee136f9d14f12bec1a360e4`.
