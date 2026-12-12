# VALID — Deux mécanismes se compensent dans le gain horaire

**43 800 origines** ; mêmes prévisions, mêmes classes canoniques et mêmes dénominateurs. Marges reproduites exactement : +1,375 point de précision équilibrée complet–censuré, et +1,482 point pour les 2 250 cas où le signe final descriptif change sous la médiane des cinq clôtures M1 à l’origine. En parallèle, la catégorie >1× la médiane des 20 amplitudes passées contribue bien +1,047 point. Les deux affirmations ne parlent pas du même sous-groupe.

| Amplitude réalisée / médiane passée | Signe sensible à l’ancre, n et contribution | Signe inchangé, n et contribution | Égalité/indéterminé, n et contribution |
|---|---:|---:|---:|
| ≤0,5× | 1 935 / **+1,245 pp** | 9 981 / **−1,145 pp** | 120 / +0,021 pp |
| 0,5–1× | 248 / +0,196 pp | 9 740 / −0,002 pp | 48 / +0,011 pp |
| >1× | 67 / +0,040 pp | 21 594 / **+1,009 pp** | 67 / −0,002 pp |

**Les grands mouvements au signe inchangé contribuent à eux seuls 73,4 % du gain net**, IC mensuel descriptif [0,660 ; 1,352] point. Dans les petits mouvements, la contribution positive des cas sensibles (+1,245, IC [1,142 ; 1,346]) est presque annulée par celle des autres (−1,145, IC [−1,362 ; −0,915]). Seulement 67 des 2 250 sensibles sont dans la catégorie forte. Dire que « le gain disparaît sans les cas sensibles », en agrégeant tout, masque donc un contraste qui subsiste sur les grands mouvements. Les tableaux ne donnent pas deux explications concurrentes exclusives : c’est un effet de compensation vérifié. Ni l’amplitude ni la sensibilité de la direction à une autre ancre ne sont disponibles au moment de prévoir. Le tableau n’identifie pas un mécanisme microstructurel ni une stratégie.

Voir [audit des rapports](../../../research/plateau_audit/reading/0009.md), [analyse d’amplitude](../20261206_s3r_exotic_contribution/REPORT.md), [analyse d’ancre](../20261212_h1_anchor_path_sustained/REPORT.md). Rejouer depuis racine d’archives pré-2022, `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python /chemin/check.py`, mêmes imports que le routeur H1 et fonction officielle `contribution.groups`. Une assertion initialement recopiée à l’unité près a été corrigée en lisant les comptes exacts du `metrics.json` historique ; aucun calcul de bande ou label changé. Aucun résultat de réserve.
