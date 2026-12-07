# H1-266 INERTIA — ralentir le changement de correction

[Protocole](../../../research/s3r_exotic/PROTOCOL_266_INERTIA.md) · [Code](../../../research/s3r_exotic/inertia_h1_266.py) · [Métriques](metrics.json)

Cinq marges/interactions H1-262 inchangées. Le décodage résiduel pénalise la vitesse de changement de la correction sur les paires d'heures valides de TRAIN, mais ne lisse pas les sorties en test. 43 800 origines Bitstamp H1 2017–21 ; 43 056 ajustées.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| CUT22 | 55,714 % | 0,245642 | 0 |
| Pénalité à 1 h | 55,687 % | 0,245615 | 395 |
| Pas de pénalité temporelle | 55,666 % | 0,245617 | 529 |
| Pénalité à 24 h | 55,693 % | 0,245614 | 400 |

Écart −0,027 point contre CUT, intervalle 95 % apparié [−0,120 ; +0,067] point ; 25 mois gagnés sur 59. La pénalité horaire réduit les bascules par rapport au résidu ordinaire, mais n'améliore pas le socle et le témoin à 24 heures fait mieux sur les deux métriques. La faible variation de Brier n'établit pas l'hypothèse. Ne pas élargir.

Tests paires exactes, trou et indépendance des labels TEST. Le cas sans pénalité est identique à H1-262 ; deux replays exacts. Aucune réserve ni PnL. Rejouer avec CUT54 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.inertia_h1_266 --out exotic266`.
