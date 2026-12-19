# BTC à J+1 : plus de données anciennes ne donne pas un meilleur score
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](aggregate.json). Même modèle statique et mêmes 731 jours BTC/USD, labels interclôture identiques à la banque. Les entrées sont les bougies déjà closes à l'origine.

| Ajustement | Exemples TRAIN | 2020 (366) | 2021 (365) | BA 2020–21 |
|---|---:|---:|---:|---:|
| TWIN gelé | — | 56,65 % | 55,70 % | 56,32 % |
| Persistance | — | 40,45 % | 44,62 % | 42,79 % |
| 2015–16 | 700 | 52,69 % | 51,00 % | 52,11 % |
| 2018–19 | 700 | 61,96 % | 53,72 % | 57,51 % |
| Combiné | 1400 | 57,69 % | 53,13 % | 55,29 % |

- Le fit récent (2018–19) atteint **61,96 % en 2020**, mais **53,72 % en 2021**. Agrégé, il dépasse TWIN de **1,20 point** avec seulement 115 corrections pour 109 dégradations ; borne appariée −1,97 point. Pour 2020 seul, la borne +0,54 point concerne **le gain relatif à TWIN**, pas le franchissement confirmé de 60 %. Le 61,96 % est un score exploratoire sur une seule année, non confirmé.
- Ajouter 700 jours anciens donne **55,29 %**, moins que le fit récent (−2,23 points, 65 corrections et 71 dégradations) et moins que TWIN. Contre TWIN, 122 corrections et 122 dégradations, mais la BA diminue car les changements n'affectent pas les classes dans les mêmes proportions. La borne contre le fit récent est −4,66 points.

**Décision :** ne pas promouvoir et ne pas sélectionner uniquement 2020. Fenêtres anciennes et récentes à effectif égal diffèrent de 5,41 points, donc la période des exemples compte. Le présent test ne sépare pas durée, régime, évolution de la microstructure ou autres causes. Aucun signal hors de ce jeu historique, réserve fermée.

Rejouer avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py DOSSIER_2015_16 DOSSIER_2018_19 DOSSIER_2020_21 BANQUE_J1_GELÉE.npz` : deux sorties identiques. Empreintes des historiques dans l’agrégat.
