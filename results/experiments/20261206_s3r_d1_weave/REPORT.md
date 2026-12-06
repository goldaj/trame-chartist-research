# D1-03 · WEAVE

**53,64 % de précision équilibrée sur la direction BTC à J+1. Aucun gain attribuable à l'ordre UTC des interactions** : le témoin de phase obtient 53,70 %. Cinq plis annuels 2017–21, mêmes 1 826 clôtures cibles que COMPASS-D1. Aucun usage de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| Nets linéaires | 53,53 % | 0,248119 |
| + moyenne de trois produits | 53,53 % | 0,248119 |
| + douze interactions WEAVE | 53,64 % | 0,248186 |
| Témoin : mêmes couples, rotation variable | 53,70 % | 0,248065 |

WEAVE – linéaire : +0,11 point (IC apparié mensuel 95 % −0,87 à +1,13; 2/5 années). WEAVE – témoin de phase : −0,06 point (−1,23 à +1,07; 3/5 années). Les trois bornes corrigées sont négatives. La hausse brute contre le socle n'établit ni un meilleur modèle ni un effet de l'heure des motifs. Le Brier des rangs seuls reste le meilleur parmi ces variantes. L'objectif de 70 % n'est pas atteint.

[Protocole avant exécution](../../../research/s3r_d1/PROTOCOL_03_WEAVE.md) épinglé à `9f46099f70d6525a9f0d8dd5ddccd51d5b81f5ce`. Tests synthétiques : paires préservées, rotation variable et interactions modifiées, invariance au niveau de prix et à une modification future, contrôles de fermeture/lacune hérités. Deux exécutions CPU monothread : JSON et NPZ privé identiques octet pour octet. Sources et empreintes dans [metrics.json](metrics.json). Réexécuter avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.weave --data input --out daily03` depuis la racine avec le corpus épinglé du pilote. Aucun prix ni prévision unitaire publié.

**Suite** : changer de mécanisme. Coupler la géométrie du dernier jour clos à son régime passé plutôt que d'ajouter des interactions entre phases UTC seules; témoin à contextes d'autres dates admissibles.
