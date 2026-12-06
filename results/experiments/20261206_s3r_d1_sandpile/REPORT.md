# D1-74 · SANDPILE

**Les cascades n'aident pas à prévoir le jour suivant.** Représenter les mouvements comme des grains qui déclenchent des chutes et se propagent à leurs voisins donne **52,72 %**, contre **54,52 %** pour TWIN (−1,80 point ; IC apparié mensuel 95 % [−2,99 ; −0,59]) sur 1 826 jours, zéro pli gagnant contre TWIN. La propagation ne bat pas le témoin qui laisse chaque case indépendante.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN seul | 54,52 % | 0,247736 |
| TWIN + cascades | 52,72 % | 0,248006 |
| TWIN + cascades, dépôts tournés de 8 heures | 52,61 % | 0,247850 |
| TWIN + compteurs sans propagation | 53,33 % | 0,247819 |

Le réordonnancement conserve exactement les dépôts totaux de chaque case ainsi que deux des quatre champs : les chutes signées cumulées et l'occupation finale. En revanche, il change au moins un champ temporel sur **1 813 jours (99,3 %)**. La propagation change le token par rapport aux compteurs sur tous les jours. La dynamique encode donc un ordre différent sans signal directionnel établi. Ce protocole ne modélise pas les ordres du marché : les « grains » sont une transformation déterministe des mouvements passés, non des volumes échangés.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_74_SANDPILE.md) · [Code](../../../research/s3r_d1/sandpile.py) · [Mesures](metrics.json). Fixtures de conservation/inversion/plateau/échelle/futur passées avec reproduction exacte de TWIN et du replay. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.sandpile --out daily74`. Réserves intactes.
