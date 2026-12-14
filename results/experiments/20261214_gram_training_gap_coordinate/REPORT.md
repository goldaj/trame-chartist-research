# GRAM — Une transformation monotone peut déplacer un seuil entre deux observations

Deux observations TRAIN définissent un intervalle : dernière valeur négative a, première positive b. Tous les seuils dans [a,b) ajustent les mêmes décisions TRAIN. Le milieu arithmétique choisi dans des coordonnées non linéaires peut se déplacer dans ce trou même quand l'ordre est exactement préservé. Toute variation reste entre a et b ; les deux bords sont vérifiés en convention stricte. Choisir la borne observée a est invariant, mais ne garantit pas une meilleure prédiction.

| Taille TRAIN | Test dans le trou | Désaccord milieu cube vs identité | Désaccord log(1+x) vs identité |
|---:|---:|---:|---:|
| 8 | 23,330 % | 3,221 % | 0,597 % |
| 32 | 5,611 % | 0,242 % | 0,038 % |
| 128 | 1,448 % | 0,016 % | 0,003 % |

127/128 répétitions valides pour 8 (une seule classe dans l'autre), 128/128 dans les autres cas. Pour 8, erreur moyenne 5,658 % au milieu identité contre **12,025 %** à la borne invariante : invariance d'encodage n'est pas performance. Le résultat justifie de publier les intervalles non observés dans un fit parcimonieux, sans prétendre qu'un changement de score hors entraînement vient toujours du token. Aucun ajustement, cible ou score de marché.

Gel `8ece3b3e8f75b6663439ec42cbd40d819e57392e`, rejeu `OPENBLAS_NUM_THREADS=1 python run.py` (NumPy).
