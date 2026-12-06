# Cycle 06 · BRIDGE : grammaires historiques, même décodeur et même cohorte

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/cc8ed1ccb429f8fe8b138b692c57c8e2df0854f5/research/s3r_exotic/PROTOCOL_06_BRIDGE.md). 60 779 entraînement et 17 520 MONITOR H1. Toutes les lignes utilisent le **même Ridge directionnel**, non les Transformers des campagnes historiques. Les versions relatives et CX1 n'utilisent que les champs du dernier token en sus des 20 entrées de mouvement. Rien n'est comparé directement au score historique d'un autre panel.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Ridge20 | 53,13 % | 0,249231 |
| G1 | 53,48 % | 0,248970 |
| G2 | 51,84 % | 0,249574 |
| CX1-96 terminal | 54,12 % | 0,248023 |
| G1 relatif terminal | 53,66 % | 0,248796 |
| G2 relatif terminal | 53,42 % | 0,248860 |
| ORBIT-4 | 54,28 % | 0,247525 |
| G1 + ORBIT-4 (primaire) | 54,16 % | 0,248333 |
| ORBIT répété, contrôle 24 colonnes | 54,21 % | 0,247736 |

Le primaire gagne +0,67 pp sur G1 (IC apparié mensuel [0,25 ; 1,09]) mais ne dépasse pas ORBIT-4 (−0,12 pp, IC [−0,50 ; +0,25]), ni le contrôle répété. CX1 terminal est proche d’ORBIT-4 (−0,16 pp, IC [−0,68 ; +0,41]). La quantification historique G2 et sa version relative ont un comportement différent sur cette comparaison, qui ne permet pas de trancher pour un décodeur non linéaire. Aucun candidat promu.

Tests de parité du descripteur calculé en lots, causalité des champs relatifs, contrat des cohortes. Deux exécutions dont métriques et cas bruts sont identiques octet pour octet. Python 3.12.16, NumPy 2.3.5, torch CPU 2.10.0 (module encodeur importé, pas d'ajustement torch) : `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.bridge --out exotic06`. [Métriques et empreintes](metrics.json). Cas bruts hors Git. Aucun jeu réservé ouvert.

**Suite** : grammaire des innovations calculées hors pli chronologique. Les références appariées du présent cycle sont valides pour ce décodeur et cette cohorte, pas pour tout modèle.
