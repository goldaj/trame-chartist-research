# Déplacer les symboles entre hausse et baisse améliore TRAIN, mais perd hors calibration

Avec cinq symboles dont le zéro, laisser le passé choisir entre **1/3, 2/2 et 3/1** change l’allocation dans **1 300 des 5 776** calibrations synthétiques. Le décodeur conserve toujours le signe et la symétrie garantit le même budget maximal. Les deux méthodes choisissent leurs centres sur TRAIN.

| Erreur moyenne de reconstruction | Budget symétrique | Budget adaptatif |
|---|---:|---:|
| TRAIN | 0,07459 | **0,03967** |
| Grille uniforme hors calibration | **0,52289** | 0,55556 |
| Fréquences de signes inversées | **0,53463** | 0,61738 |

L’erreur adaptative monte d’environ **6,2 %** sur grille uniforme et **15,5 %** quand les fréquences changent de signe. Sur la grille uniforme elle gagne dans 62 calibrations, perd dans 912 et ne change rien dans 4 802. L’optimisation exploite bien les observations déjà vues mais peut laisser trop peu de résolution au signe qui redeviendra important. Conserver un témoin 2/2, ou fixer une règle de repli avant le test, est indispensable pour juger une allocation modulable ; ne pas choisir la plus flatteuse après coup.

C’est de la reconstruction sur un alphabet artificiel, pas de la direction BTC. Pas de prix ni de réserve. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `node check.mjs`.
