# D1-171 CARRYCHOIR : quel financement bouge le plus ?

Sur 1 826 clôtures cibles 2017–21 : **53,95 %** équilibré, contre **54,52 %** pour TWIN, écart -0,568 point (intervalle 95 % apparié mensuel [-1,206 ; 0,025]). Contrôles : orientation seule 54,23 %, ETH tourné 54,16 %. Brier 0,247870 contre 0,247736. 26 décisions modifiées (masse 1,43 %) ; 3/20 mois ajustables au-dessus de TWIN. Aucun gain établi.

2193 règlements nominaux communs des perpétuels BTCUSDT et ETHUSDT [Binance](https://www.binance.com/en/support/faq/detail/360033525031), déjà épinglés dans H1-245. Neuf règlements continus et retard de deux heures : 727 origines de jointure complète et 610 ajustées. Mesurer l'amplitude relative des changements, pas le niveau, puis voir si leur sens est commun. Tests : inverser dominance à signes égaux, unité des taux, futur, trou et délai, labels SCORE inutilisés et deux exécutions identiques octet pour octet. Prix et prévisions par date privés.

[Protocole avant exécution](https://github.com/goldaj/trame-chartist-research/blob/b39926c53a24d1564722ce5ca688758137a2d3fd/research/s3r_d1/PROTOCOL_171_CARRYCHOIR.md). Rejouer avec données Bitstamp, TWIN38 et sources H1-245 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.carrychoir_d1_171 --out daily171`. Réserves 2022–26 fermées ; pas d'ordres ni extrapolation de rentabilité.
