# Cycle 08 · BRAID : signatures de trajectoires H1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/ae3b5839de7f79f61fa6d4daec9292e970b5a0ce/research/s3r_exotic/PROTOCOL_08_BRAID.md). BTC/USD Bitstamp, même cohorte : 60 779 entraînement et 17 520 MONITOR. Trois canaux simultanés (temps, rendement, variation de volume) ; pas d'ordre intra-bougie simulé.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Ridge20 | 53,13 % | 0,249231 |
| ORBIT-4 | 54,28 % | 0,247525 |
| BRAID degré 1 | 53,00 % | 0,248855 |
| BRAID degré 2 | 54,09 % | 0,247992 |
| BRAID degré 3 | 54,20 % | 0,247802 |
| BRAID degré 3, incréments renversés | 54,20 % | 0,247802 |
| ORBIT + BRAID, primaire | 54,39 % | 0,247490 |
| ORBIT + cordes, même largeur | 54,11 % | 0,247449 |

Écart primaire : +0,11 pp vs ORBIT-4 (IC apparié mensuel 95 % [−0,25 ; +0,46]), +0,28 pp vs les cordes (IC [−0,06 ; +0,61]). Les cordes font légèrement mieux en Brier. L'inversion à la fois sur TRAIN et MONITOR est **une permutation des axes tensoriels** sur ce dictionnaire complet, donc n'enlève pas l'information à un Ridge symétriquement pénalisé : elle constitue un contrôle d'équivalence, pas un placebo de chronologie. Le témoin à cordes retire effectivement l'ordre sans changer les totaux ou le nombre nominal de champs. Aucun candidat promu.

Tests : exponentielle d'un segment, Chen sur deux incréments non colinéaires, invariant de volume et causalité. Deux exécutions identiques octet pour octet. `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.braid --out exotic08` avec Python 3.12.16 / NumPy 2.3.5 et le corpus H1 épinglé. [Métriques et empreintes](metrics.json) ; aucune cible post-2021 ni cas brut publié.

**Suite** : même grammaire simple et alternative à des budgets non linéaires strictement appariés, pour séparer décodeur et richesse du token plutôt que hausser le nombre de champs seul.
