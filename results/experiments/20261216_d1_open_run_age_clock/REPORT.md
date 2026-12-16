# J+1 — L’âge du mouvement en cours à minuit ne bat pas TWIN

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| TWIN | **56,652 %** | **55,698 %** |
| Bilan du signe de chaque corps | 54,533 % | 55,630 % |
| Âge et signe de la série terminale | 56,560 % | 51,498 % |
| Bord du début, chemin renversé | 55,421 % | 51,657 % |
| Bord tourné de huit heures | 55,144 % | 52,848 % |

Même cohortes : 366 et 365 cibles, 1 075 observations d’amorce et 180 jours de mémoire du correcteur. Le signe et la tranche d’âge changent dans 294 et 280 cas sous rotation, et 285 et 298 sous renversement. Une série terminale a au moins deux corps dans 179 et 182 cas, mais son âge futur n’est jamais utilisé. Le vrai bord devance les deux témoins d’ordre en 2020 mais pas en 2021. Contre TWIN : −0,092 point (IC mensuel [−3,904 ; +3,435]) et −4,200 points [−7,787 ; −1,095]. Brier du candidat moins bon les deux années ; aucune promotion. Ce test ne couvre pas d’autres règles d’ouverture basées sur amplitude ou volume.

Précontrôle UTC local avec trou et bascules d’heure, même histogramme avec âge différent, mutation de la future étiquette. Rejeu un fil CPU `python check.py parent.py loader.py`, emprunt au [parent J+1 gelé](../20261215_d1_minute_ordinal_displacement_conflict/check.py) `df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b`, chargeur `10c6180e85ec6d893f128f902da9568d4825835b`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
