# H1-206 SLIPKNOT : le dénouement des écarts entre places ne bat pas CUT

**55,673 %** contre **55,714 %** (−0,041 point ; intervalle apparié [−0,072 ; −0,011] point). Signes seuls 55,692 % ; rotation 55,699 %. Brier du candidat et de CUT pratiquement identique (0,245643 contre 0,245642). La contrainte sur l'amplitude des deux mouvements n'apporte pas de gain directionnel.

43 800 origines, dont 37 404 avec fenêtres comparables et 36 386 ajustables. 56 décisions changent (0,13 % pondérés), huit des 51 mois ajustables dépassent CUT. Les variations d'écarts entre BTC/USD et BTC/USDT ne sont pas un taux de conversion ni une mesure d'arbitrage effectivement réalisable.

[Protocole avant score](../../../research/s3r_exotic/PROTOCOL_206_SLIPKNOT.md) · [Code](../../../research/s3r_exotic/slipknot_h1_206.py) · [Agrégats et empreintes](metrics.json). Deux exécutions identiques, fixtures causalité et trous OK. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.slipknot_h1_206 --private crossvenue02 --out exotic206`. Réserves 2022–26 intactes.