# J+1 · TWOPARSE-OPEN : lire le préfixe ne suffit pas
Au lieu de corriger seulement à la rare fermeture double, le décodeur lit l’ensemble des états encore atteignables. Les deux parcours restent possibles ensemble dans au moins un préfixe sur 263 dates ; un parcours au moins reste possible à la dernière lettre sur 794 dates. Deux fenêtres seulement ferment effectivement en double (comme D1-865).

| Variante, entraînement long | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| États ouverts, toutes origines | 53,979 % |
| Histogramme et extrémités seuls | 53,801 % |
| États calculés après permutation de l'intérieur | 53,725 % |
| Correction si au moins un état encore actif | 54,572 % |

L’IC du résultat premier contre TWIN est de [−2,037 ; +0,896] points, pour 193 changements de direction. La variante limitée aux parcours actifs a le pire Brier des variantes à entraînement long (0,247988 contre 0,247736 TWIN). Le décodeur ouvert n'apporte donc pas de gain établi, malgré un périmètre exploitable plus grand. Aucune variante n’est une confirmation indépendante.

Protocole préenregistré, oracle sur 243 mots, deux répétitions identiques. Réserve fermée. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/twoparseopen_d1_866.py /tmp/twoparseopen866`.

**Erratum ultérieur :** [le contrôle D1-864…869](../20261210_valid_daily_clock_sweep/REPORT.md) distingue l’agrégation décalée utilisée ici de son alignement UTC corrigé.
