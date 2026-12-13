# H+1 · Quand les flux acheteurs ETHBTC et PAXG s’opposent

Sur **8 708 heures appariées**, **53,627 % contre 53,750 % CUT**, −0,123 point, IC par semaines [−0,373 ; +0,147]. Le signal opposé apparaît à **4 418** origines, mais **203** décisions changent : **96** réparations pour **107** dommages. Le Brier calculé sur le score relatif au seuil ne s'améliore pas. Ce diagnostic ne valide ni une force de rappel ni une fuite vers l'or.

| Bras sur mêmes dates | Précision équilibrée |
|---|---:|
| CUT | 53,750 % |
| Différence sur flux opposés | 53,627 % |
| Même différence sur toutes les dates | 53,716 % |
| Signe seul, même masque d'opposition | 53,592 % |
| Flux PAXG trois heures plus ancien, même masque | 53,782 % |
| Deux flux additifs sans garde | 53,488 % |

Comparé au signe à masque identique, la variation continue ajoute **+0,035 point**, IC [−0,417 ; +0,489]. Le témoin PAXG ancien fait nominalement mieux sans gain confirmé (IC contre CUT [−0,136 ; +0,216]). Ne pas le promouvoir rétrospectivement. Même support de décision potentiel des deux bras à masque, provenance commune Binance et horloge simulée ; aucun mélange mécanique des prix ni témoignage de l'or spot.

**2 875 heures** d'ajustement avant 2021 ; semestres séparés, SHA, fixtures et deux sorties identiques. Réserve fermée. `OPENBLAS_NUM_THREADS=1 python run.py archives_ETHBTC archives_PAXG archive_cut.npz` (NumPy). [Protocole](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json).