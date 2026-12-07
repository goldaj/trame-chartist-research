# D1-135 PHASEWALL : la cadence native du financement ne bat pas TWIN

**54,18 %** contre **54,52 %** (−0,34 point ; intervalle apparié [−1,00 ; +0,32] point). Signes séparés 54,26 %, décalage 54,39 %. Le Brier monte à 0,247824 contre 0,247736. Mesurer la variation signée du financement à sa cadence native et la rapprocher de la direction spot n'apporte pas de gain établi.

Sur 1 826 clôtures cibles 2017–21, 727 sont éligibles et 610 ajustables ; 42 décisions changent (2,32 % de masse équilibrée), six des 20 mois ajustables dépassent TWIN. La couverture des règlements n'est pas uniforme sur le panel. Le décalage de disponibilité est conservateur ; les données ne constituent ni un carnet ni une série des liquidations.

[Protocole avant score](../../../research/s3r_d1/PROTOCOL_135_PHASEWALL.md) · [Code](../../../research/s3r_d1/phasewall_d1_135.py) · [Agrégats et empreintes](metrics.json). Deux exécutions identiques, fixtures causalité et trous OK. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.phasewall_d1_135 --private funding_sources --out daily135`. Réserves 2022–26 intactes.