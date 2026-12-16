# J+1 — Coupe à mi-volume : 59,937 % en 2020, sans réplication en 2021

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Déplacement total du jour | 57,765 % | 51,751 % |
| Coupe fixe à midi | 58,430 % | 53,850 % |
| Coupe à mi-volume réel | **59,937 %** | 53,877 % |
| Coupe à mi-volume après rotation | 56,777 % | 54,171 % |

366 + 365 cibles, 1 075 jours d’amorce et aucun jour de volume total nul. Dans chaque lot, la coupe diffère de midi sur 321 jours mais les deux signes des segments ne changent que **93** fois. Heure médiane de coupe 14 h UTC puis 13 h UTC; quartiles 12/15 h. Le volume tourné change le token sur 114 puis 100 jours.

Le candidat gagne **+3,285 points** contre TWIN en 2020, IC apparié mensuel [−1,726 ; +8,125], 46 réparations/39 dégradations ; il perd **−1,821 point** en 2021 [−4,167 ; +0,806], 26 réparations/32 dégradations. Le Brier est meilleur puis pire que TWIN. En 2021 il ne bat pas non plus le volume tourné. **59,937 % est inférieur à 60 %** : il ne faut pas lire le nombre arrondi à l’unité comme seuil franchi. Pas de nouvelle grille ni promotion.

La règle dépend du volume total déjà clos ; son token naît uniquement à minuit UTC même si la coupure interne est plus tôt. Le test vérifie l’horloge UTC avec trou et bascules d’heure, la mutation d’une future clôture et le déplacement de la coupe à cours inchangés. Rejeu un fil CPU `python check.py parent.py loader.py`, [parent](../20261215_d1_minute_ordinal_displacement_conflict/check.py) `df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b`, chargeur `10c6180e85ec6d893f128f902da9568d4825835b`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
