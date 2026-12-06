# Cycle 27 · MIRROR : signe, énergie et symétrie des segments

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/982f3fc492baac32e99a13ee38b160c494dacf5e/research/s3r_exotic/PROTOCOL_27_MIRROR.md). 43 800 origines H1 2017–21 des mêmes cinq plis RIFT-CHECK, embargo 20 h. M1 uniquement avant la clôture du bloc observé. Reproduction bit à bit des cas et bras inchangés.

| Année | Ancre + heure | RIFT trié | MIRROR signé | Énergie seule | MIRROR complet |
|---|---:|---:|---:|---:|---:|
| 2017 | 53.46 % | 53.82 % | 53.68 % | 53.38 % | 53.71 % |
| 2018 | 56.66 % | 57.27 % | 57.08 % | 56.82 % | 57.30 % |
| 2019 | 55.60 % | 56.25 % | 56.56 % | 55.38 % | 56.80 % |
| 2020 | 56.00 % | 56.06 % | 56.10 % | 56.02 % | 56.41 % |
| 2021 | 53.63 % | 54.35 % | 53.28 % | 53.47 % | 53.46 % |
| Regroupé | 55.01 % | 55.50 % | 55.28 % | 54.95 % | 55.46 % |

Primaire : +0,45 pp contre ancre (IC apparié mensuel [+0,15 ; +0,76]), positif 4 années sur 5. +0,51 pp contre énergie seule (IC [+0,22 ; +0,81]), −0,04 pp contre RIFT trié (IC [−0,34 ; +0,29]). L'énergie seule fait −0,06 pp sous l'ancre (IC [−0,14 ; +0,03]). Cela montre qu'ici les valeurs signées et leurs contrastes sont nécessaires au diagnostic, et que la chronologie des deux blocs n’est pas nécessaire pour retrouver la plupart du gain, sans montrer que MIRROR bat RIFT. Aucun seuil de 60 % atteint ou validé. Les mêmes périodes ont déjà été explorées.

Deux exécutions identiques octet pour octet ; contrôle de permutation, énergie invariante sous inversion de signe et intervention future. `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.mirror --out exotic27` sous Python 3.12.16 / NumPy 2.3.5 avec les archives épinglées. [Métriques et empreintes](metrics.json), données par cas hors Git, aucun jeu réservé ouvert.

**Suite** : passer du découpage à frontières fixes à une géométrie des pics locaux sur un budget apparié, ou tester quelles composantes signées suffisent. Ne pas traiter la répétition des plis comme un nouvel échantillon de confirmation.
