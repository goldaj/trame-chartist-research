# D1-139 PHASELOCK : décaler le gabarit ne bat ni TWIN ni l'heure fixe

**53,73 %** contre **54,52 %** (−0,79 point ; intervalle apparié [−2,37 ; +0,94] points). Sans décalage : 54,00 %. Gabarit déformé : 52,81 %. Le Brier baisse de 0,247736 à 0,247459 (−0,11 % relatif descriptif), mais aucune amélioration de direction n'est établie.

1 826 clôtures cibles 2017–21 ; 1 706 ajustables, 225 décisions changent (12,38 % de masse équilibrée), 18 des 56 mois ajustables dépassent TWIN. Le fait de pouvoir aligner un motif n'est pas la preuve que sa phase relative informe sur la prochaine clôture.

[Protocole avant score](../../../research/s3r_d1/PROTOCOL_139_PHASELOCK.md) · [Code](../../../research/s3r_d1/phaselock_d1_139.py) · [Agrégats et empreintes](metrics.json). Deux exécutions identiques, inversion de phase, causalité et trous OK. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.phaselock_d1_139 --out daily139`. Réserves 2022–26 intactes.