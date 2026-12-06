# D1-57 · GAPDAY : ouvertures signées préférables aux amplitudes seules, pas à TWIN

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/347b3b0a099cd05297fec487af9551b20e51b82a/research/s3r_d1/PROTOCOL_57_GAPDAY_D1.md) · [Code](../../../research/s3r_d1/gapday.py) · [Mesures](metrics.json).

Sur les mêmes 1 826 origines D1 2017–21 (1826 avec ouvertures valides), les sauts avant l'ouverture horaire et la part compensée par le corps atteignent **54,36 %** de précision équilibrée contre **54,52 %** pour TWIN, écart −0,16 point, IC apparié 95 % [−1,28 ; +0,92]. Le bras frugal atteint 54,42 % et le témoin tourné 53,92 %. La seule comparaison qui franchit son seuil préfixé est celle des magnitudes non signées (53,87 %, écart +0,49 point, borne corrigée +0,08 point, quatre années gagnées). Un signe qui bat son témoin ne suffit pas à en faire une amélioration sur TWIN. Rien n'est promu.

Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.gapday --out daily57`. CPU, Python 3.12.16, NumPy 2.3.5, Bitstamp historique épinglé. Fixtures d'identité saut+corps, compensation, invalidité, unité et futur ; deux répétitions identiques octet pour octet. Agrégats uniquement. Réserves intactes et aucune action de trading.
