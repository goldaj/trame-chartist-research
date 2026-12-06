# D1-68 · MOSAÏQUE

**Pas de gain prédictif pour les triangles de revisite.** Sur 1 826 jours, le graphe réel atteint **54,36 %**, contre **54,52 %** pour TWIN (−0,16 point ; IC apparié mensuel 95 % [−0,48 ; +0,12]), et **54,41 %** pour le même graphe rebranché à degrés constants. Le graphe réel ne gagne aucune des cinq années face au rebranché. Il fait descriptivement mieux qu'un modèle lisant le degré et le rang final, mais pas de manière établie.

| Version | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN seul | 54,52 % | 0,247736 |
| TWIN + triangles réels | 54,36 % | 0,247728 |
| TWIN + triangles rebranchés | 54,41 % | 0,247728 |
| TWIN + densité, degré et rang terminal | 53,62 % | 0,247760 |

L'échange de deux liens conservant tous les degrés était possible sur 1 765 journées ; il changeait le token sur 564 jours (30,9 %). La fixture distingue deux triangles d'un hexagone de mêmes degrés. Le contrôle réarrange bien une partie de la structure, mais un échange local n'est pas une randomisation uniforme. Le graphe encode la répétition de profils de blocs plutôt qu'un retour au même prix exact. Les rendements horaires sont en bps ; sommes et variations sont arrondies à dix décimales pour les comparaisons d'égalité.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_68_MOSAIC.md) · [Code](../../../research/s3r_d1/mosaic.py) · [Mesures](metrics.json). TWIN reproduit exactement, tests d'échelle et causalité passés, double exécution égale octet à octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.mosaic --out daily68`. Cible et réserves inchangées.
