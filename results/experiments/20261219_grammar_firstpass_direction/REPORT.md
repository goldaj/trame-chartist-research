# H+1 : mieux lire le premier passage ne prédit pas mieux l’heure suivante
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](aggregate.json). Le [gain d'observabilité](../20261219_grammar_minute_first_passage_observability/REPORT.md) sur l'heure précédente est réel, mais la question ici est la direction de la **prochaine** clôture Bitstamp BTC/USD.

685 origines TRAIN (novembre 2019), 743 DEV (décembre 2019), mêmes dates pour tous les bras et labels natifs exacts. La dernière heure Binance BTC/USDT finit au moins une heure avant la décision. Le signe fin est activé pour 194/743 cas ambigus à l'heure et résolus à 5 minutes (26,11 %). Le placebo utilise exactement le même masque mais un signe d'au moins 24 h plus ancien.

| Bras | Balanced accuracy |
|---|---:|
| CUT gelé | 60,966 % |
| Enveloppe horaire et indicateur de résolution, sens omis | 59,905 % |
| + sens résolu à 5 min | 59,095 % |
| + sens retardé, masque intact | 59,097 % |

L'ajout du signe fait **19 corrections et 25 dégradations** par rapport à l'enveloppe (borne −2,26 points), et **37/37** face au témoin retardé (borne −1,51 point). Il perd aussi face à CUT (borne −4,53 points). **Pas de promotion ni relance de ce seuil sur le même lot.** Le >60 % de CUT concerne ce mois exploratoire seulement, pas les performances sur deux ans ni une confirmation indépendante. Marchés USD/USDT distincts, réception historique non vérifiée.

Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py DOSSIER_BINANCE DOSSIER_BITSTAMP BANQUE_H1_GELÉE.npz` ; deux sorties identiques et six fixtures passent. Aucun prix, signal par origine ou accès à la réserve.
