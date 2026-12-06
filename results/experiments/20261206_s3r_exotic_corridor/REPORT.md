# H1-80 · CORRIDOR

**55,669 % contre 55,714 % pour CUT**. 43 800 origines, cinq plis annuels 2017–21, mêmes cibles H1 et embargo que CUT. La projection est causale minute par minute ; résultats exploratoires, réserve 2022–26 fermée.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT | 55,714 % | 0,245642 |
| CORRIDOR (4 champs) | 55,669 % | 0,245636 |
| Centre médian | 55,596 % | 0,245736 |
| Permutation des positions | 55,565 % | 0,245634 |
| Dernier résidu seul | 55,650 % | 0,245615 |

CORRIDOR – CUT : −0,045 point, IC mensuel apparié 95 % −0,199 à +0,108 point, 1 année sur 5 en faveur du candidat. L'ordre des excursions a battu sa permutation (+0,105 point, IC +0,045 à +0,166; 5/5), mais le témoin médian n'est pas clairement battu (+0,073 point, IC −0,082 à +0,229; 3/5). Pas de progrès sur le critère préinscrit, ni de preuve de capacité indépendante.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_80_CORRIDOR.md) : `e75df3159b3eefa5e71c22bdb9ff0eb5dd3d3725`. Tests synthétiques : prévision sur rampe, invariance d'échelle et des résidus déjà observés quand un point futur change, transitions connues et lacune M1. Double exécution CPU monothread : JSON et NPZ privé identiques octet pour octet, [empreintes et agrégats](metrics.json). Réexécuter avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.corridor --manifest input-manifest.json --out exotic80`. Aucun prix ou cas unitaire publié.

**Suite** : passer de la compression géométrique à la robustesse causale d'un token. Tester si plusieurs rééchantillonnages disjoints de la trajectoire préservent ou contredisent le même signe de récupération; témoins à densité et retard identiques. Ne pas traiter une réduction du bruit comme un résultat avant comparaison à CUT.
