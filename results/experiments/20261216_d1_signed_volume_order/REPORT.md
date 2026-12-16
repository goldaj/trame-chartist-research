# J+1 — Le volume juste avant un retournement horaire n’aide pas la direction du lendemain

| MONITOR | Token de volume | Témoin circulaire | Signe du déplacement | TWIN | Réparées / dégradées vs TWIN |
|---|---:|---:|---:|---:|---:|
| 2020, 366 jours | 56,086 % | 55,527 % | 57,765 % | 56,652 % | 34 / 40 |
| 2021, 365 jours | 50,228 % | 50,868 % | 51,751 % | 55,698 % | 14 / 34 |

Par rapport à la rotation, les intervalles mensuels appariés à 95 % du gain sont [−2,99 ; +3,36] points et [−4,28 ; +2,96]. Le témoin préserve les volumes dans leur signe, mais recode 198 puis 189 jours. Le Brier est aussi légèrement moins bon que celui du témoin les deux années. Ce découpage ne justifie pas de relancer des variantes de rang sur le même lot.

Rejeu : `PYTHONPATH=. python check.py parent.py loader.py` dans le checkout TRAME avec les données Bitstamp du parent. Parent Git `df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b`, loader `10c6180e85ec6d893f128f902da9568d4825835b`, empreintes vérifiées par le loader ; TRAIN 1 075 jours. Précontrôle UTC local passé sur trois marqueurs. On note avant d’actualiser le modèle. Aucun ordre, aucune réserve.
