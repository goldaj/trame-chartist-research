# J+1 · Un miroir grossier sur deux ne correspond pas au miroir fin

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Au **même premier front grossier**, 40/72 jours satisfont le miroir fin en 2020, 34/71 en 2021. Autoriser les différences internes non signées conserve 60 et 59 jours ; l’écart signé retrouve exactement les 40 et 34, comme annoncé par la preuve synthétique. Il s’agit d’un accord au premier front, pas d’une affirmation qu’une clôture fine ne viendra jamais après.

| TRAIN 2017–19, BA | 2020, 366 j | 2021, 364 j |
|---|---:|---:|
| TWIN local | 56,696 % | **55,838 %** |
| Acceptation fine au front commun | 56,696 % | 55,838 % |
| Acceptation par écart absolu | **57,639 %** | 54,775 % |
| Détail signé de l’écart | 55,544 % | 55,582 % |
| Dernier signe | 55,161 % | 54,482 % |
| Durée | 56,901 % | 54,751 % |

Le +0,943 point du témoin absolu en 2020 vient de 5 réparations et 1 dommage, borne inférieure zéro ; l’année suivante il fait 4/8. Le contrôle près de la période ne confirme pas non plus : le détail signé monte à 56,119 % sur 3 changements (2/1), borne −0,538. Pas de promotion. **Le gain vérifié est une distinction de représentation, pas une meilleure prévision**. UTC et fixtures réussis ; `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ`. Aucun prix, prévision individuelle ou accès à la réserve.
