# D1-130 CHRONOPATH : aligner activité du réseau et prix ne bat pas TWIN

**53,96 %** contre **54,52 %** (−0,56 point ; intervalle apparié [−1,61 ; +0,38] point). Séparer les fréquences donne 53,88 % et décaler le réseau donne 53,75 %. Le Brier du candidat est proche du Brier de TWIN (0,247752 et 0,247736). L'alignement ne montre pas de gain directionnel robuste.

Sur 1 826 clôtures cibles 2017–21, 1 706 sont ajustables. 61 décisions changent (3,34 % de masse équilibrée), 14 des 56 mois ajustables dépassent TWIN. La fenêtre s'arrête trois dates de fin de jour avant l'origine pour limiter le risque de disponibilité ; l'archive historique ne démontre ni l'absence de révisions ni la date de diffusion.

[Protocole avant score](../../../research/s3r_d1/PROTOCOL_130_CHRONOPATH.md) · [Code](../../../research/s3r_d1/chronopath.py) · [Agrégats et empreintes](metrics.json). Deux exécutions identiques, fixtures causalité et trous OK. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.chronopath --private network_sources --out daily130`. Réserves 2022–26 intactes.