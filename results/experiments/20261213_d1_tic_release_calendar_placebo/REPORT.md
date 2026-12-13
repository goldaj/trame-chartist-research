# J+1 · Calendrier TIC sans contenu

| MONITOR | Jours | TWIN | Date officielle | Même jour/horaire +7 j |
|---|---:|---:|---:|---:|
| 2020 | 366 | 56,652 % | 57,731 % | 56,395 % |
| 2021 | 365 | 55,698 % | 54,787 % | 54,266 % |
| Ensemble | 731 | 56,317 % | 56,399 % | 55,444 % |

L'écart contre TWIN passe de **+1,079 point à −0,910 point** sur les deux fenêtres prévues. Sur 731 jours, **+0,083 point**, IC mensuel descriptif 95 % **[−1,018 ; +1,301]**, quinze réparations pour douze dommages, avec 168 jours activés par bras. Le contraste direct contre le placebo est **+0,956 point [−0,413 ; +2,376]** : non tranché. Dans le JSON, la clé historique `cut` représente le comparateur du tableau (TWIN ou placebo dans le contraste direct). Le Brier calculé sur le score relatif au seuil change également de sens entre 2020 et 2021.

Même légère hausse agrégée qu'à [H+1](../20261213_h1_tic_release_calendar_placebo/REPORT.md), sans stabilité à J+1 ni preuve d'effet. Ne pas traiter 2020 seul comme un gain transférable. Pour tester de nouvelles éditions, comparer aux dates officielles **sans contenu** et au témoin à même support sur cohortes chronologiques ; pas de sélection à partir des chiffres ci-dessus.

Contrôle minuit UTC trois cas réussi, 1 826 clôtures exactes vérifiées et deux relectures CPU identiques. NumPy : `OPENBLAS_NUM_THREADS=1 python run.py index_tic.json archive_twin.npz`. Pas d'accès à la réserve ni de sorties par cas publiées. [Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json).