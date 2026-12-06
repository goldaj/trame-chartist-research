# H1-132 · CONTRIBUTION : l’écart de CUT se concentre sur les mouvements au-dessus du rythme récent

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/93467d7eba900ac53c5e0ffd956545187923d38a/research/s3r_exotic/PROTOCOL_132_CONTRIBUTION.md) · [Code](../../../research/s3r_exotic/contribution.py) · [Mesures](metrics.json).

CUT et CENSOR à −5 min restent gelés, sur les mêmes 43 800 origines 2017–21 et la cible officielle. Leurs décisions diffèrent sur 10 482 heures (23,93 %). L'amplitude réalisée est rapportée à la médiane des 20 dernières amplitudes H1 à l'origine. Les contributions s'additionnent, car chaque tranche utilise les mêmes dénominateurs de hausses et de non-hausses globaux.

| Amplitude réalisée / médiane passée | Heures (%) | Part des désaccords (%) | Contribution (points) | IC corrigé (points) |
|---|---:|---:|---:|---:|
| Petite (≤0,5×) | 27,48 | 28,59 | +0,12 | [-0,19 ; +0,41] |
| Intermédiaire (0,5–1×] | 22,91 | 23,16 | +0,21 | [-0,07 ; +0,50] |
| Grande (>1×) | 49,61 | 48,24 | +1,05 | [0,62 ; +1,53] |

L'écart canonique est **+1,37 point** (55,71 % contre 54,34 %). Les mouvements dépassant la médiane récente constituent 49,61 % des cas et **76,20 % de cet écart brut** (+1,05 point sur +1,37). Les deux tranches inférieures sont compatibles avec zéro après correction. C'est l'inverse de l'hypothèse descriptive initiale selon laquelle le gain serait surtout concentré sur les petits déplacements. Cela n'annule pas la dépendance au prix de départ mesurée en H1-120 et ne sépare pas les causes possibles. L'amplitude réalisée n'est disponible qu'après l'origine : ce diagnostic ne constitue ni une règle de prédiction ni un test indépendant.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.contribution --out exotic132`. Python 3.12.16, NumPy 2.3.5, CPU. Contrôles de labels exacts, empreintes et conservation du différentiel ; deux répétitions identiques octet pour octet. Agrégats uniquement. Réserves intactes et aucune action de trading.
