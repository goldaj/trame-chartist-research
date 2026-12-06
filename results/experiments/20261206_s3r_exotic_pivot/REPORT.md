# Cycle 31 · PIVOT : les trois rangs ont-ils besoin du segment actif ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/a73f084e828afec3c000106717578b6bc50e62fb/research/s3r_exotic/PROTOCOL_31_PIVOT.md). Cinq plis annuels 2017–21, 43 800 origines BTC/USD Bitstamp H1, mêmes ancre, cible, Ridge, seuil de TRAIN et embargo de 20 h. Un rang mesure où le segment se termine par rapport aux points qu'il a traversés. Chaque variante ajoute trois rangs et le même masque aux huit champs communs.

| Année | Ancre | RIFT | Actif | Calme | Récent | Ancien | Entier | Selon l'énergie |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,82 % | 53,54 % | 53,08 % | 53,38 % | 53,31 % | 53,46 % | 53,55 % |
| 2018 | 56,66 % | 57,27 % | 57,10 % | 56,85 % | 57,06 % | 56,78 % | 57,23 % | 56,79 % |
| 2019 | 55,60 % | 56,25 % | 56,80 % | 55,75 % | 56,71 % | 55,56 % | 57,19 % | 56,79 % |
| 2020 | 56,00 % | 56,06 % | 56,27 % | 56,07 % | 56,51 % | 55,62 % | 56,58 % | 56,31 % |
| 2021 | 53,63 % | 54,35 % | 54,15 % | 53,30 % | 53,61 % | 53,86 % | 53,55 % | 54,04 % |
| Regroupé | 55,01 % | 55,50 % | 55,52 % | 54,95 % | 55,39 % | 54,97 % | **55,54 %** | 55,44 % |

**Attribution négative.** Le rang du bloc actif bat les témoins calme (+0,57 pp) et ancien (+0,55 pp) cinq années sur cinq, bornes simultanées inférieures +0,20 et +0,17 pp. Mais il ne bat pas le bloc récent de façon nette (+0,13 pp ; IC95 [−0,17 ; +0,42]) et n'améliore pas le rang sur les deux blocs entiers (−0,02 pp ; IC95 [−0,35 ; +0,31]). Le rang entier donne aussi le plus petit Brier du panel (0,24560). La sélection par activité n'est donc pas nécessaire pour retrouver le score ponctuel sur ce panel, sans preuve d'équivalence ou d'amélioration indépendante. Hypothèse plus précise : la position de clôture sur un trajet récent explique au moins une partie du signal. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : égalité d'activité déterministe, inversion des signes, M1 manquant sans sélection de cas, intervention future, parité avec SPINE et replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.pivot --out exotic31`. [Métriques et provenance](metrics.json) ; aucune donnée par cas publiée ni réserve ouverte.

**Suite :** tester si la cohérence ou le désaccord des trois rangs entre échelles est informatif au-delà de leurs valeurs seules. Contrôler budget et rotations de signes, puis revenir à une autre famille si ce mécanisme n'améliore pas le rang entier.
