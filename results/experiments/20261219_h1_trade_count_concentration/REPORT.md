# Le rythme des échanges minute n’améliore pas la direction H+1
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 557 heures TRAIN août et 720 heures DEV septembre 2019. Une frontière exclue pour éviter d’ajuster sur un résultat de septembre. Toutes les étiquettes Bitstamp BTC/USD concordent avec la banque ; données Binance BTC/USDT retardées au minimum d’une heure, unité et source non confondues.

| Modèle | Exactitude équilibrée sur les mêmes 720 heures |
|---|---:|
| CUT gelé | 55,06 % |
| Totaux et forme simple | 55,71 % |
| Ajout des deux caractéristiques temporelles du nombre d’échanges | 54,93 % |
| Même ajout retardé de sept jours | 54,88 % |

Le détail temporel change 84 décisions vs CUT (42 réparations, 42 dégradations) et ne bat pas le modèle qui reçoit seulement les totaux et la forme simple (écart −0,79 point ; borne inférieure −2,40 points). Le léger avantage brut du statique sur CUT n'est pas confirmé (borne −1,74 point). Pas de promotion. Un test limité à une venue et un mois ne permet pas de trancher sur d’autres signatures de carnet.
Double rejeu identique : `a89b60ce175da496bbf3bb3a65b1f7e5f762bfaf7df6dd20bf87e714a7adb843`. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BINANCE_M1_2019 BITSTAMP_H1_2019 CUT.npz` avec archives et banque dont hashes dans metrics. Aucune réserve ni conclusion de rentabilité.