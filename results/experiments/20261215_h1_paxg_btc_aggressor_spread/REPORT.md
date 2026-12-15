# H+1 — L’écart d’achats PAXG–BTC ne bat pas le flux BTC seul

| Précision directionnelle équilibrée BTC/USD | 1er semestre 2021 | 2e semestre 2021 |
|---|---:|---:|
| CUT | 52,64 % | **54,95 %** |
| Flux BTC/USDT seul | **53,15 %** | 54,39 % |
| Flux PAXG/USDT seul | 52,96 % | 54,11 % |
| Flux PAXG moins BTC | 53,02 % | 54,38 % |
| Même contraste avec PAXG retardé de 24 h | 52,88 % | 54,27 % |
| Recalibration à couverture égale sans le flux | 53,05 % | 54,04 % |

Le contraste fait **+0,37 puis −0,57 point** contre CUT, avec intervalles [−0,63 ; +1,43] et [−1,26 ; +0,09]. Il fait légèrement moins bien que BTC seul sur les deux lots, y compris sur support commun (4 310 et 4 388 h). Les flux sont normalisés séparément au sein de chaque paire sur l'activité des trois heures clôturées, sans injection du prix BTC/USDT ou PAXG dans le modèle. Aucun signal directionnel confirmé.

Vérification des **40 ZIP** ; 12 enregistrements à clôture non standard rejetés (5 PAXG et 7 BTC comptés dans leurs propres archives, pas 12 incidents distincts). Aucune reconstruction de PAXG avant la fenêtre d’entraînement de septembre 2020 et aucune assimilation à l’or spot. Horloge UTC, assertions et repli CUT sur les mêmes absences ; pas de réserve lue. Rejeu avec `PYTHONPATH=. python check.py base.py dossiers_PAXG dossiers_BTC`, un fil sous verrou H1. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](metrics.json).
