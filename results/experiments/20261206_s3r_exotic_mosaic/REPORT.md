# Cycle 05 · MOSAIC : jusqu’à 19 683 contextes nominaux

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/31317e6a179b3b4fc252397274977399fb30fe3f/research/s3r_exotic/PROTOCOL_05_MOSAIC.md). BTC/USD Bitstamp H1, mêmes 60 779 origines TRAIN et 17 520 MONITOR. Même cible, même seuil directionnel et même bootstrap mensuel.

| Bras | Direction équilibrée | Brier | Contextes terminaux observés en TRAIN |
|---|---:|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 | 1 |
| Ridge20 | 53,13 % | 0,249231 | — |
| ORBIT-4 | 54,28 % | 0,247525 | — |
| Ridge 9 symboles | 54,08 % | 0,247986 | — |
| MOSAIC-1 | 53,37 % | 0,248113 | 3 / 3 |
| MOSAIC-4 | 54,09 % | 0,248065 | 41 / 81 |
| MOSAIC-6 | 54,13 % | 0,248936 | 249 / 729 |
| MOSAIC-9, primaire | 53,67 % | 0,250113 | 2 303 / 19 683 |
| MOSAIC-9 placebo | 48,84 % | 0,252492 | 2 303 / 19 683 |

MOSAIC-9 perd 0,61 pp contre ORBIT-4 (IC apparié [−1,09 ; −0,10] pp), et 0,42 pp contre MOSAIC-4 (IC [−0,87 ; +0,04]). Aucun candidat promu. 20,22 % des origines d'évaluation en profondeur 9 ont moins de 32 visites en TRAIN ; 0,84 % ont un contexte inédit. Les 19 683 cases ne sont pas 19 683 paramètres informés : 2 303 terminaux et 4 631 nœuds non racine observés sur toutes les profondeurs. Le Brier se dégrade alors que la profondeur croît au-delà de 4.

Reproduction : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.mosaic --out exotic05` sur Python 3.12.16 / NumPy 2.3.5 avec le corpus H1 épinglé. Deux sorties identiques octet pour octet ; contrôles de repli, niveau, mots et mutation du futur. [Métriques et empreintes](metrics.json), cas bruts hors Git. Aucun nouvel accès aux jeux réservés. 

**Suite :** renforcer les références appariées G1/G2/CX96 sur la même horloge H1. Pour la prochaine grammaire, traiter des innovations par prédicteurs TRAIN à découpe chronologique, avec reconstruction de résidus réellement hors pli.
