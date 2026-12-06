# D1-53 · ENERGYPATH : horloge de variation sans gain

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/ae4290fdf7edb4b42a43849b9adbaec26b677c15/research/s3r_d1/PROTOCOL_53_ENERGYPATH_D1.md) · [Code](../../../research/s3r_d1/energypath.py) · [Mesures](metrics.json).

Sur les mêmes 1 826 origines D1 2017–21, repérer 25 %, 50 % et 75 % de la variation quadratique donne **53,94 %** de précision équilibrée contre **54,52 %** pour TWIN, écart −0,58 point, IC apparié 95 % [−1,75 ; +0,51]. Les trois heures fixes donnent 53,97 %, les rendements permutés 53,26 %, le bras frugal 53,76 %. ENERGYPATH ne bat la référence qu'une année sur cinq ; aucun critère corrigé franchi. Le témoin permuté a le meilleur Brier brut, descriptif uniquement. Rien n'est promu.

Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.energypath --out daily53`. CPU, Python 3.12.16, NumPy 2.3.5, Bitstamp historique épinglé. Fixtures de seuil d'énergie, heure fixe, prix et futur ; contrôle de conservation du rendement et deux répétitions identiques octet pour octet. Agrégats uniquement. Réserves intactes et aucune action de trading.
