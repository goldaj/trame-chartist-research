# Cycle 04 · PULSE : horloge de volume

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/dee8e3153e684de1b159ed7d81728e9dad766a2d/research/s3r_exotic/PROTOCOL_04_PULSE.md). BTC/USD Bitstamp H1, mêmes 60 779 origines TRAIN et 17 520 MONITOR, mêmes coupures et Ridge que ORBIT. Aucun filtre de prévision basé sur le volume futur. Volume historique relatif à sa propre médiane.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Ridge20 | 53,13 % | 0,249231 |
| ORBIT-4 | 54,28 % | 0,247525 |
| PULSE-3 | 52,51 % | 0,249308 |
| PULSE-24 | 53,35 % | 0,248722 |
| PULSE-36 | 53,35 % | 0,248674 |
| Horloge physique | 53,19 % | 0,248261 |
| PULSE-36, ordre des marques inversé | 53,29 % | 0,248684 |
| ORBIT + PULSE-36 (primaire) | 53,99 % | 0,247873 |
| ORBIT répété, 40 colonnes | 54,25 % | 0,247780 |

Le bras primaire perd 0,29 point sur ORBIT-4 (IC apparié mensuel 95 % [−0,85 ; +0,24] pp) ; le contrôle à 40 colonnes est également devant, écart incertain. L’ordre des marques ne contribue pas clairement : gain +0,05 pp, IC [−0,04 ; +0,16]. Pas de promotion. Ceci invalide le codage testé, pas toutes les variantes de rythme.

Tests de signes, âges, masques, modification du futur et multiplication des unités. Deux exécutions identiques octet pour octet. Depuis la racine, Python 3.12.16 et NumPy 2.3.5 avec le corpus H1 épinglé : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.pulse --out exotic04`. Voir [métriques et empreintes](metrics.json). Cas bruts hors Git ; aucune cible post-2021 calculée.

**Suite** : architecture de décodage non linéaire et contrôlée, tester des interactions entre rangs/innovation et des témoins à capacité équivalente. ORBIT-4 reste l’ancre exploratoire, pas un candidat validé.
