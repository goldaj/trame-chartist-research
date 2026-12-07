# D1-177 BULKHEAD : franchir les trois cloisons de la veille

Sur 1 826 clôtures cibles 2017–21 : **53,89 %** équilibré, contre **54,52 %** pour TWIN, écart -0,636 point (intervalle 95 % apparié mensuel [-1,218 ; -0,079]). Rotation 54,24 %, niveaux plus anciens 54,14 %. Brier 0,247747 contre 0,247736. 27 décisions modifiées (masse 1,47 %) ; 0/5 années au-dessus de TWIN. Aucun gain établi.

Trois niveaux fixés avant la journée lue, pas d'ajustement à sa trajectoire ; six champs de fréquence et de sens par moitié. Calcul dans le log-ratio à la même clôture d'ancrage. La rotation préserve rendements et point final mais diffère sur les niveaux traversés ; voir fixture à même terminal. Tests d'échelle, futur, écart de calendrier, TWIN gelé et deux exécutions identiques octet pour octet. Prix et prévisions par date privés.

[Protocole avant exécution](https://github.com/goldaj/trame-chartist-research/blob/58418a65663681ea589c2916a1003799421a2262/research/s3r_d1/PROTOCOL_177_BULKHEAD.md). Rejouer avec données Bitstamp et TWIN38 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.bulkhead_d1_177 --out daily177`. Réserves 2022–26 fermées ; pas d'ordres ni extrapolation de rentabilité.
