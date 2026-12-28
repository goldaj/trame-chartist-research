# Attribution du signal LAG30 — comparaison au COUNT complet

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/c55606ef85bd9f5c85c412c9c778c47c714d233c/research/glass_ceiling/20261228_world_peer_reliability_lag_control/PROTOCOL.md). 72 replays/évaluations, 8 704 contrôles synthétiques, 32/32 couples BA et taux brut d'anciens bras reproduits exactement (LAST, COUNT court, COUNT complet et LAG30 dans 8 fenêtres-cibles). Pas une parité de vecteurs prouvée par les seuls scores. 16 SHA, aucune acquisition, mêmes dates de test. TRAIN rapproché 272/637 et complet 330/695 sur deux fenêtres. Aucun accès aux années réservées.

| Cible (2020–21) | COUNT court | COUNT complet | LAG30 | LAG-MAJ | LAG-COUNT | ROT-LAG | BEST-LAG | Poids actuels, signes retardés |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 57.901 % | 59.011 % | 59.954 % | 55.104 % | 53.323 % | 57.947 % | 55.579 % | 54.252 % |
| ETH | 55.506 % | 55.506 % | 55.948 % | 57.178 % | 56.252 % | 54.166 % | 55.520 % | 56.376 % |
| XRP | 57.538 % | 57.029 % | 54.812 % | 55.191 % | 52.867 % | 55.764 % | 54.148 % | 54.667 % |
| LTC | 51.533 % | 51.533 % | 52.243 % | 52.774 % | 51.700 % | 53.270 % | 51.191 % | 52.258 % |

**BTC LAG30 reste à 59,954 % contre COUNT complet 59,011 %** : +0,944 point, 60 changements de décision (36 réparations, toutes hausses ; 24 dommages dont 23 baisses et 1 hausse), +12 correctes nettes et borne descriptive −0,314 point. Score brut 59,918 % contre 58,276 %. La différence n'est pas entièrement expliquée par le TRAIN raccourci, mais ne franchit pas le critère statistique. LAG30 51,474 % vs COUNT complet 51,968 % en 2019, aucun transfert. LAG-MAJ 55,104 % et LAG-COUNT 53,323 % ne reproduisent pas ce point brut, ROT-LAG 57,947 % (76 votes distincts du signal, 43 bascules de décision face à LAG30), BEST-LAG 55,579 %, poids contemporains avec signes retardés 54,252 %. Le poids historique particulier et son moment comptent dans ce lot ; ces comparaisons exploratoires ne prouvent pas que la fiabilité cause l'amélioration. ETH LAG-MAJ 57,178 % contre COUNT 55,506 %, borne descriptive +0,014 point, mais autre cible et pas de qualification simultanée. XRP poids actuels/retards 59,563 % en 2019 (vs 56,689 %), puis 54,667 % : échec de transport. Ne pas sélectionner sur ces observations. Aucune promotion ni 60 % confirmé. [Mesures](metrics.json).
