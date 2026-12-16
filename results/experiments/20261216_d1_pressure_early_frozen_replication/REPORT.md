# J+1 — Le pilote gelé à 60,26 % ne se répète ni en 2018 ni en 2019

Même pression rebond/chute et mêmes témoins que dans le [pilote gelé](../20261216_d1_intraday_recovery_pressure/REPORT.md), sans nouveau seuil ni choix de modèle. TRAIN propre avant chaque année avec garde de vingt jours, 365 mêmes cibles par lot.

| Précision directionnelle équilibrée | 2018 | 2019 |
|---|---:|---:|
| TWIN | **49,917 %** | **52,500 %** |
| Correcteur par déplacement signé seul | 47,643 % | 49,824 % |
| Pression rebond/chute | 47,628 % | 52,467 % |
| Chemin tourné | 47,095 % | 49,525 % |
| Borne basse absolue 95 % du candidat | 43,068 % | 47,321 % |

L’effet propre du chemin plutôt que la rotation est +0,533 puis +2,942 points ; les deux intervalles appariés par mois incluent zéro. Le candidat demeure sous TWIN et le Brier est plus mauvais que celui de TWIN les deux années. Sur la série descriptive 2018–21, seul **2020** franchit 60 % et seul 2020 bat TWIN. Les échecs de transfert vers 2018, 2019 et 2021 sont conservés ; la grammaire n’est pas promue. Aucune conclusion prospective à partir de ces lots.

Vérification UTC, empreintes et mutation du label futur. Rejeu `python check.py frozen.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
