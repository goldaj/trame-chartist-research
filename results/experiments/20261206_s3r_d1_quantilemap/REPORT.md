# D1-55 · QUANTILEMAP : déplacement des quantiles horaires sans gain

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/837c72d670e810a2436612756ba67dde06a690de/research/s3r_d1/PROTOCOL_55_QUANTILEMAP_D1.md) · [Code](../../../research/s3r_d1/quantilemap.py) · [Mesures](metrics.json).

Sur les mêmes 1 826 origines D1 2017–21, les cinq quantiles donnent **52,88 %** de précision équilibrée contre **54,52 %** pour TWIN, écart −1,64 point, IC apparié 95 % [−3,32 ; +0,03]. Le bras frugal donne 53,11 %, le témoin hebdomadaire 52,61 %, le témoin médiane–IQR 52,27 %. Le témoin affine exécute la formule définie par le centre médian et la pente IQR/0,5 ; ses deux quantiles centraux équidistants ne coïncident pas nécessairement avec q25/q75 empiriques en cas d'asymétrie. Une seule année gagnée contre TWIN et aucun contraste corrigé franchi. Le Brier légèrement meilleur du bras frugal reste descriptif. Rien n'est promu.

Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.quantilemap --out daily55`. CPU, Python 3.12.16, NumPy 2.3.5, Bitstamp historique épinglé. Fixtures d'inversion, dissymétrie des queues et invariances ; deux répétitions identiques octet pour octet. Agrégats uniquement. Réserves intactes et aucune action de trading.
