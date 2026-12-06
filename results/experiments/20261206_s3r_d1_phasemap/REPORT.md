# D1-49 · PHASEMAP : les surprises par phase UTC n’améliorent pas TWIN

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/962dc860ecf0789e7c6a10c62ecba54744436a2c/research/s3r_d1/PROTOCOL_49_PHASEMAP_D1.md) · [Code](../../../research/s3r_d1/phasemap.py) · [Mesures](metrics.json).

Sur 1 826 origines D1 2017–21 (1826 avec fenêtres complètes), l'ajout du profil sur sept jours atteint **53,99 %** de précision équilibrée contre **54,52 %** pour TWIN, écart −0,53 point, IC apparié 95 % [−2,11 ; +1,00]. Variante courte : 54,27 % ; agrégation non phasée : 54,00 % ; historisation décalée de six heures : 54,18 %. La grammaire ne bat TWIN qu'une année sur cinq ; aucun critère corrigé franchi. Le témoin décalé donne un Brier descriptivement meilleur, non qualifié. Rien n'est promu.

Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.phasemap --out daily49`. Python 3.12.16, NumPy 2.3.5, CPU, Bitstamp historique épinglé. Fixtures de signe, horloge à trou, invariance à l'unité et au futur ; deux répétitions identiques octet pour octet. Agrégats uniquement, réserves intactes et aucune action de trading.
