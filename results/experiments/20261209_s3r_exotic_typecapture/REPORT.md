# H1-886 · TYPECAPTURE

**Une troisième forme qui capture un rôle fréquent ne bat pas CUT.** Deux formes de corps doivent avoir des traductions à la fois stables et différentes en classes de mèche sur quatre bougies. La coupe intervient lorsqu’une troisième forme occupe un rôle déjà attribué, et non lorsqu’elle complète le lexique par la troisième classe de mèche. Aucune bougie future ne réécrit le mot. Une absence de volume ou d’amplitude casse la fenêtre de cinq bougies au lieu de la comprimer.

| Variante | Fermetures 2017–21 | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| Capture M1 | 6 230 | 55,695 % | 55,674 % |
| Capture M5 | 531 | 55,698 % | 55,700 % |
| Nouveau type avec rôle libre ou capturé (M1) | 7 184 | 55,675 % | 55,713 % |
| Type connu qui change de traduction (M1) | 5 960 | 55,619 % | 55,649 % |
| CUT gelé | repli, 43 800 origines | 55,714 % | 55,714 % |

La règle M1 ferme 14,2 % des heures, à 17 minutes médianes contre 30 pour M5. Elle gagne beaucoup d’exemples en remontant le passé (527 à 1 328 fermetures TRAIN), mais le score long est inférieur de 0,040 point à CUT (IC 95 % par mois [−0,102 ; +0,020]). Sur ses 6 230 fermetures, 56,335 % contre 56,616 % pour CUT ; 218 décisions changées. M1 et M5 ne ferment ensemble que 73 heures ; leurs scores sur ce petit commun sont diagnostiques et n’atteignent pas l’objectif global. Brier global 0,245659 contre 0,245642. La qualification ne teste pas le pouvoir de prédiction du prochain symbole, ni une source or intrahoraire.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/typecapture_h1_886.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques à l’octet ; fixtures de capture/faux témoin, barre inactive et invariance au suffixe. Archive de prédictions privée. Python 3.12.16/NumPy 2.3.5. Depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/typecapture_h1_886.py /tmp/trame-typecapture
```
