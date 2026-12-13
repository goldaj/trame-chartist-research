# H+1 · Calendrier TIC sans chiffres

| MONITOR | Heures | CUT | Date officielle | Même jour/horaire +7 j |
|---|---:|---:|---:|---:|
| 2020 | 8 760 | 56,830 % | 56,917 % | 56,817 % |
| 2021 | 8 760 | 53,807 % | 53,878 % | 53,723 % |
| Ensemble | 17 520 | 55,308 % | 55,386 % | 55,258 % |

**+0,078 point**, intervalle exploratoire apparié par semaines à 95 % **[−0,022 ; +0,193]** contre CUT. 1 728 heures actives pour les deux bras ; 59 réparations contre 43 dommages avec les dates officielles, 80 contre 85 pour le placebo. Le bras officiel change en pratique des prédictions vers la hausse sur ce lot, sans démontrer qu'il identifie de l'information publiée. L'effet agrégé sur le Brier du score relatif au seuil est quasiment nul (−0,0000073) et change de signe entre les années. Aucune analyse du contenu des avis et aucun seuil atteint.

Les 24 heures absentes de la série gelée restent absentes dans tous les bras ; elles ont été détectées par un premier contrôle trop strict avant tout ajustement, puis la garde a accepté les trous sur la grille UTC sans les remplir. Pas de changement des bornes d'évaluation. Empreintes contrôlées, deux exécutions identiques, réserve fermée. Reproduction : `OPENBLAS_NUM_THREADS=1 python run.py index_tic.json archive_cut.npz` (NumPy). Un futur modèle avec valeurs TIC devra battre ce témoin sans contenu sur les **mêmes** origines, et non uniquement CUT. Ici, les intervalles sont vs CUT, pas un test direct des deux calendriers. [Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json).