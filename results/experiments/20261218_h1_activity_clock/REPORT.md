# BTC H+1 : phases à budget égal de volume ou de mouvement

**Hypothèse non retenue.** Les deux découpages se rapprochent davantage de CUT que les quarts d'heure fixes, mais les horloges permutées font au moins aussi bien. Le gain sur les quarts fixes ne prouve donc pas que la séquence réelle des phases apporte un signal.

| Version | Exactitude équilibrée | Corrections / erreurs ajoutées vs CUT |
|---|---:|---:|
| CUT gelé | 55,308 % | 0 / 0 |
| Statique seul | 54,898 % | 282 / 367 |
| Quatre quarts d'heure fixes | 54,764 % | 278 / 386 |
| Quatre quarts du mouvement absolu | 54,854 % | 333 / 427 |
| Quatre quarts du volume | 54,907 % | 345 / 429 |
| Mouvement, ordre permuté | 54,926 % | 327 / 407 |
| Volume, ordre permuté | 54,910 % | 325 / 408 |

Horloge de volume : −0,401 point contre CUT (IC 95 % par jour UTC, −0,708 à −0,093) ; horloge de mouvement : −0,454 point (−0,730 à −0,163). Les deux perdent contre CUT en 2020 et en 2021. L'écart de 0,003 point entre volume réel et volume permuté n'est pas interprété comme un effet.

Le [protocole](PROTOCOL.md) était fixé avant exécution. 26 277 heures TRAIN 2017–2019, 17 520 heures MONITOR 2020–2021, 100 % des labels MONITOR reproduits depuis les clôtures ; trois historiques horaires incomplets au début de TRAIN. Entrée la plus récente : minute précédant l'origine. Une phase vide signifie qu'une observation a franchi plusieurs seuils simultanément. [Code](run.py) et [métriques](metrics.json). Réserve 2022–2026 non ouverte.
