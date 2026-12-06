# H1-122 · PERSISTENCE : l'avantage du plein décroît dans l'heure
[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/90fa2dab2c2241e1ca2898416327eafe38ab30a0/research/s3r_exotic/PROTOCOL_122_PERSISTENCE.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/persistence_check.py). 43800 / 43800 cas communs ; mêmes modèles et seuils, aucune réestimation. Les scores intermédiaires sont des diagnostics de modèles figés, pas de nouveaux modèles ni cibles promues.

| Départ et arrivée | Signes différents du canonique | CUT complet | CUT à −5 min | Écart |
|---|---:|---:|---:|---:|
| Clôture, +close1 min | 20068 | 50,87 % | 46,64 % | 4,23 pt |
| Clôture, +close15 min | 14466 | 56,12 % | 52,58 % | 3,53 pt |
| Clôture, +close30 min | 11054 | 56,31 % | 53,88 % | 2,42 pt |
| Clôture, +close5 min | 17660 | 54,27 % | 50,70 % | 3,57 pt |
| Clôture, +close60 min | 0 | 55,71 % | 54,34 % | 1,37 pt |
| Médiane, +median1 min | 21191 | 39,52 % | 46,80 % | -7,27 pt |
| Médiane, +median15 min | 15003 | 50,97 % | 52,52 % | -1,56 pt |
| Médiane, +median30 min | 11575 | 52,41 % | 53,64 % | -1,23 pt |
| Médiane, +median5 min | 18540 | 46,97 % | 50,57 % | -3,60 pt |
| Médiane, +median60 min | 2273 | 52,72 % | 54,34 % | -1,62 pt |

**Depuis la vraie clôture**, l'écart plein–censuré vaut +3,57 points à +5 minutes puis +1,37 point à +60 minutes, soit −2,20 points (IC corrigé 97,5 % **−2,97 à −1,47**). **Depuis la médiane de départ**, le signe du contraste est opposé à tous les instants testés : −3,60 points à +5 min puis −1,62 à +60, soit +1,98 point d'évolution (IC corrigé **+1,25 à +2,72**). Le classement dépend donc de la marque de départ dès les premières minutes, et la dépendance est quantitativement plus forte au début de l'heure. Cela ne démontre ni un mouvement de carnet ni un artefact intégral du score. Les 55,71 % sur le label et l'horizon H1 convenus sont inchangés.

CPU NumPy 2.3.5, empreintes H1/M1 et sorties source 54/115. Fenêtres jointes aux timestamps exacts, contrôles du canonique et des instants intermédiaires. Deux exécutions donnent les mêmes agrégats. Rejouer CUT-54 et CENSOR-115, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.persistence_check --manifest input-manifest.json --out exotic122`. Aucune réserve ni valeur par date publiée.
