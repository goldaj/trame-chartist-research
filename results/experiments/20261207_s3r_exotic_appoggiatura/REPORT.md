# H1-241 APPOGGIATURA : un contretemps faible entre deux accents

**55,680 %** sur 43 800 origines H1 2017–21, contre **55,714 %** pour CUT. Écart -0,035 point, intervalle 95 % apparié mensuel [-0,079 ; 0,012]. Contrôles : centre tourné 55,717 %, signes seuls 55,675 %. Brier 0,245635 contre 0,245642 pour CUT. 107 décisions modifiées (masse 0,244 %) ; 16/59 mois ajustables au-dessus de CUT. Gain et seuil 60 % non établis.

L'ornement est petit et inverse entre deux mouvements forts de même signe. La rotation associe d'autres centres sans modifier leur histogramme, et le témoin des seuls signes garde le zigzag sans l'amplitude. Les fixtures séparent [3, −1, 3] de [−1, 3, 3], et le signe seul traite [1, −3, 1] comme ornement alors que le candidat le rejette. Invariance unité/futur, écart d'heure exact, SCORE absent de l'ajustement, CUT hors support. Rejeu exact des métriques et de l'archive privée, aucun prix ni prévision horaire publié.

[Protocole avant exécution](https://github.com/goldaj/trame-chartist-research/blob/95b2f52d443d056fb2fcee6112f366df57494b94/research/s3r_exotic/PROTOCOL_241_APPOGGIATURA.md). Rejouer avec données Bitstamp et CUT54 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.appoggiatura_h1_241 --out exotic241`. Réserves 2022–26 fermées ; pas d'ordres ni extrapolation de rentabilité.
