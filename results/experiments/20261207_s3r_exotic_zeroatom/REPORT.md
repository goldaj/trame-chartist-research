# H1-233 ZEROATOM

**55,256 %** en estimant séparément les égalités, sous **55,714 %** pour CUT. Le témoin à taux d'égalité TRAIN constant donne **55,272 %** ; modèle direct sur le même token et même mélange CUT, **55,254 %**. Delta vs CUT −0,458 point, IC95 % apparié mensuel [−0,676 ; −0,243], aucune année favorable. 2 781 changements face à CUT (6,35 % de masse équilibrée), mais gain de +0,002 point seulement sur le témoin direct. Brier direction 0,246595 contre 0,245642 ; Brier événement égalité plus haut que la constante historique dans les quatre années ajustées.

Les **49 égalités sur 43 800 origines** (0,112 %) sont conservées dans la catégorie officielle « non-hausse ». Répartition 2017→21 : 29, 13, 4, 3, 0. Une égalité de deux clôtures n'implique pas que le prix n'ait pas bougé pendant l'heure. Le test ne porte pas sur une hausse au-delà de frais ou d'un seuil de prix. Conclusion de ce pilote : les égalités exactes, trop rares, ne justifient pas un traitement de cette forme pour améliorer la direction.

Deux exécutions, métriques et archive privée identiques ; fixtures encodage causal, cohérence des labels, bornage probabiliste, isolement des labels futur. Réserves 2022–26 intactes. [Protocole avant calcul](/research/s3r_exotic/PROTOCOL_233_ZEROATOM.md) · [Code](/research/s3r_exotic/zeroatom_h1_233.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.zeroatom_h1_233 --out exotic233
```
