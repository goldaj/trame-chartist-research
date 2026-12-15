# J+1 — Les excursions intrajournalières autour de la droite n’aident pas

Les 24 log-corps du dernier jour clos sont cumulés, puis la droite entre les extrémités est soustraite. Les excursions mesurent le côté, les ruptures et la plus longue séquence du trajet résiduel. Tous les bras ont les mêmes dates, même information brute et même modèle ; le témoin inversé relit le jour déjà clos sans voir la suite.

| Période | TWIN | Tronc simple | Tronc + excursions | Tronc + excursions inversées |
|---|---:|---:|---:|---:|
| 2018–19 (730 j) | 51,32 % | 49,02 % | 46,22 % | 46,63 % |
| 2020–21 (731 j) | 56,32 % | 52,59 % | 52,55 % | 53,65 % |

Précision équilibrée. L’ajout d’excursions pénalise aussi le Brier face au tronc simple sur les deux lots. La lecture chronologique est plus faible que l’inversion récente de **1,10 point** (IC [−2,11 ; −0,17] pour le delta chronologique−inversé) ; l’inversion reste elle-même sous TWIN. Aucun avantage stable des quatre traits choisis.

Le contrôle mathématique confirme que l’inversion réfléchit le trajet résiduel, tout en laissant inchangés durée et tronc simple. On rejette ce codage dans ce pilote, pas toute forme de segmentation par excursion. Pas de test financier, ni accès à la réserve. [Protocole avant fit](PROTOCOL.md) · [Code](check.py) · [Résultats](metrics.json).
