# H1-247 HUBERCAL : une correction moins sensible aux erreurs extrêmes

**55,192 %** sur 43 800 origines H1 2017–21, contre **55,714 %** pour CUT. Écart -0,523 point, intervalle 95 % apparié mensuel [-0,832 ; -0,213]. Contrôles : moindres carrés 55,475 %, poids ex ante issus de la confiance de CUT 55,491 %. Brier 0,247921 contre 0,245642 pour CUT. 6328 décisions modifiées (masse 14,458 %) ; 23/59 mois ajustables au-dessus de CUT. Gain et seuil 60 % non établis.

Mêmes 18 colonnes (16 retours, marge, intercept) et même fusion, huit itérations déterministes sur poids Huber de TRAIN uniquement, sans changement de la cible ni exclusion d'erreurs. Gabarit de test vérifie l'atténuation d'une valeur extrême et le point fixe univarié à 1e-10, pas une preuve de convergence pour tout corpus. Fixtures invariance d'unité/futur, trou, SCORE absent de l'ajustement et CUT hors support. Rejeu exact des métriques et de l'archive privée, aucun prix ni prévision horaire publié.

[Protocole avant exécution](https://github.com/goldaj/trame-chartist-research/blob/f1bc3519a4ec47a37c4b3999b3694592d9d8b549/research/s3r_exotic/PROTOCOL_247_HUBERCAL.md). Rejouer avec données Bitstamp et CUT54 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.hubercal_h1_247 --out exotic247`. Réserves 2022–26 fermées ; pas d'ordres ni extrapolation de rentabilité.
