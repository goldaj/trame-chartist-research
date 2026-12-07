# D1-166 TWOWORLDS : confiance du modèle selon le côté de la volatilité

Sur 1 826 clôtures cibles 2017–21 : **53,27 %** équilibré, contre **54,52 %** pour TWIN, écart -1,252 point (intervalle 95 % apparié mensuel [-2,957 ; 0,519]). Calibration sans état 53,29 %, état vieux de sept jours 52,75 %. Brier 0,247980 contre 0,247736. 223 décisions modifiées (masse 12,29 %) ; 18/56 mois ajustables au-dessus de TWIN. Aucun gain établi.

Un seul modèle résiduel mensuel, quatre colonnes (intercept pénalisé, marge, part signée d'énergie, interaction). Même seuil ; 1826 origines de jointure complète et 1706 ajustées, référence conservée ailleurs. Le témoin sans état sépare l'intérêt d'une simple calibration de l'interaction. Tests : inversion des signes préservant la variance totale, fenêtre causale, échelle, écart de calendrier, labels SCORE inutilisés et deux exécutions identiques octet pour octet. Prix et prévisions par date privés.

[Protocole avant exécution](https://github.com/goldaj/trame-chartist-research/blob/eed34405421a8d2a40f54628665aaf3569f51633/research/s3r_d1/PROTOCOL_166_TWOWORLDS.md). Rejouer avec données Bitstamp et TWIN38 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.twoworlds_d1_166 --out daily166`. Réserves 2022–26 fermées ; pas d'ordres ni extrapolation de rentabilité.
