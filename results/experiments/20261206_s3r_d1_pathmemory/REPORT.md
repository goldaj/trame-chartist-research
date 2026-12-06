# D1-56 · PATHMEMORY : persistance du signe sans gain

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/ef79539b2f730ca695fd656440c36b9b25d6ea11/research/s3r_d1/PROTOCOL_56_PATHMEMORY_D1.md) · [Code](../../../research/s3r_d1/pathmemory.py) · [Mesures](metrics.json).

Sur les mêmes 1 826 origines D1 2017–21, les produits de rendements aux quatre distances donnent **53,62 %** de précision équilibrée contre **54,52 %** pour TWIN, écart −0,90 point, IC apparié 95 % [−2,23 ; +0,43]. Témoin permuté à 53,70 %, signe seul à 53,57 %, une distance seule à 53,24 %. PATHMEMORY ne bat TWIN que deux années sur cinq ; aucun contraste corrigé franchi. Le Brier légèrement meilleur du bras sans pondération d'amplitude reste descriptif. Rien n'est promu.

Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.pathmemory --out daily56`. CPU, Python 3.12.16, NumPy 2.3.5, Bitstamp historique épinglé. Fixtures d'alternance, plats, conservation, unité et futur ; deux répétitions identiques octet pour octet. Agrégats uniquement. Réserves intactes et aucune action de trading.
