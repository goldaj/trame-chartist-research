# H+1 — Repli hiérarchique : un gain probabiliste minuscule, sans gain de direction
Deux lots BTC Bitstamp indépendants dans le temps, 17 519 heures chacun. Quartiles figés sur 8 760 h de 2017 ; chaque répétition en ligne note avant d'apprendre. Le témoin est le même modèle de concentration sans repli. Aucun changement de CUT.

| Variante | Brier ordinal 2018–19 | Brier ordinal 2020–21 | Exact 2018–19 / 2020–21 |
|---|---:|---:|---:|
| Concentration figée | 0,206381 | 0,204664 | 27,741 % / 28,226 % |
| Repli 96 figé | 0,206148 | 0,204489 | 27,741 % / 28,226 % |
| Concentration en ligne | 0,205729 | 0,204099 | 27,970 % / 28,598 % |
| Repli 24 en ligne | 0,205715 | 0,204086 | 27,958 % / 28,637 % |
| Repli 96 en ligne | 0,205680 | 0,204054 | 27,907 % / 28,592 % |

Le Brier s'améliore de ~0,02 % relatif en ligne avec 96 pseudo-observations ; l’exactitude recule légèrement, donc le critère pré-enregistré conjoint n'est **pas satisfait en ligne**. Le modèle figé améliore le Brier sans changer les modes, mais reste moins performant en Brier ordinal que le repli en ligne sur ces lots (la perte ne décompose pas calibration et résolution). Direction CUT locale inchangée 57,27 % / 55,31 %, réserve fermée. Intervalles descriptifs par semaines dans les résultats, pas de validation confirmatoire.

Exécuter depuis la racine avec `PYTHONPATH=. python check.py <lecteur de référence épinglé par SHA>`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
