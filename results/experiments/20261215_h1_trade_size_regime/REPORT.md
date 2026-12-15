# H+1 · La taille moyenne des transactions ne départage pas les heures

Essayé selon le protocole gelé `5917f4a9330e9fc34cbc41a989513b0bf6a621ba`. Sur les archives BTC/USDT binance 1h, 8 462 origines 2019 TRAIN et 8 760 / 8 759 origines d'évaluation Bitstamp. Fenêtres communes aux trois variantes pour 8 459 / 8 476 heures, maintien explicite de CUT ailleurs. La dernière bougie de toute variable clôt à t−1h.

| Bras | 2020 BA | 2021 BA |
|---|---:|---:|
| CUT | 56,819 % | 53,813 % |
| Rendements seuls | 56,701 % | 53,859 % |
| Taille moyenne d’une transaction | 56,815 % | 53,916 % |
| Volume coté non divisé | 56,836 % | 53,880 % |
| Taille moyenne retardée de 24h | 56,724 % | 53,938 % |

La taille moyenne ne dépasse pas CUT en 2020 (71 corrections/71 dommages) et gagne seulement +0,103 pp en 2021 (99/90; IC95 % par semaines −0,219 à +0,398 pp). Le témoin retardé la dépasse en précision équilibrée en 2021; le volume non divisé a le meilleur Brier des bras cette année (0,248080 contre 0,248092 pour la taille et 0,248218 CUT). Aucun gain propre au montage, aucun ajustement supplémentaire sur ce lot. Le retard conserve une information de régime; ce n'est pas un null indépendant.

Fixtures réussies : modifier le nombre de transactions à volume identique distingue le candidat du témoin; modifier l'heure t est sans effet; une clôture manquante bloque le token. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <archives-BTCUSDT-1h-2019-2021-et-CHECKSUM> <CUT-gelé.npz>`. [Résultats et empreintes](metrics.json), [code](check.py). Aucun prix individuel publié. Réserve 2022–26 fermée.