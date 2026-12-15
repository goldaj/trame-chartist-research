# H1 — La première boucle prix–flux existe, sans avantage directionnel

Le signe du rendement BTC et le signe du flux acheteur ETH/BTC forment un chemin de douze heures. Le seuil appris sur **8 519 fenêtres 2020** est 10 unités d’aire double. En 2021, l’aire finale est nulle alors qu’un seuil avait été franchi sur **67 fenêtres** au premier semestre et **74** au second : l’information structurelle de la fixture existe aussi sur ce lot.

| Score directionnel | S1 2021 (4 344 h) | S2 2021 (4 416 h) |
|---|---:|---:|
| CUT local | **52,644 %** | **54,950 %** |
| Deux sommes de signes | 52,322 % | 54,435 % |
| Aire terminale | 52,453 % | 54,793 % |
| Premier franchissement | 52,316 % | 54,614 % |
| Premier franchissement, ETH/BTC retardé de 24 h | 52,428 % | 54,932 % |

Le premier franchissement dégrade le résultat directionnel de **0,328 / 0,336 point** face à CUT ; les intervalles mensuels appariés restent compatibles avec zéro. En S2 il est inférieur à l’axe retardé (écart −0,318 point ; IC −0,534 à −0,133). Le Brier est aussi moins bon que CUT dans les deux semestres. Pour les trois bras qui utilisent la relation, les axes ont les mêmes masques et les absences retombent sur CUT ; 4 238 / 4 334 fenêtres sont complètes. On a testé un descripteur de première frontière **dans une fenêtre causale glissante**, pas un nouvel horodatage de la cible ni un parseur récursif continu. Pas de raison de le substituer à CUT sur cette source.

Les 24 archives ETH/BTC et la tranche Bitstamp pré-2022 sont vérifiées par empreinte. La troncature des données à l’origine et le signe opposé sous échange des axes passent. Rejeu sous verrou H1, un fil : `PYTHONPATH=. python check.py base.py feed.py dossier_ETHBTC` ; base épinglée et [parseur ETH/BTC](../20261215_h1_ethbtc_aggressor_flow/check.py). [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
