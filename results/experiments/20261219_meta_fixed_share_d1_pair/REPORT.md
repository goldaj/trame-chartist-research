# Le routeur à oubli fixe J+1 ne dépasse pas TWIN en BTC
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). La paire daily/compass vient d'un [diagnostic rétrospectif TRAIN](../20261219_meta_three_recent_d1_grammars/REPORT.md), sans optimiser le routeur sur 2020/21. 731 dates Bitstamp BTC/USD, banque gelée, ACK des étiquettes modélisé comme un jour après clôture, contrôle par altération de suffixe réussi.

| Règle | Exactitude équilibrée | Changements d’expert |
|---|---:|---:|
| TWIN | 56,32 % | — |
| Expert TRAIN fixe | 51,14 % | 0 |
| Partage 5 %, décisions quotidiennes | 54,27 % | 46 |
| Sans partage | 54,56 % | 13 |
| Partage, décision tous les 28 jours (phase 0) | 55,00 % | 10 |
| Partage, retard sept jours | 52,99 % | 46 |

Le routeur adapte mieux que le choix fixe de cette paire, mais ne bat ni la version sans partage ni TWIN. Il répare 62 décisions et en dégrade 74 vs TWIN ; borne inférieure −4,66 points, écart ponctuel −2,05. Le score supérieur de la cadence 28 j est descriptif pour une seule phase et ne contredit pas la qualification synthétique. Ne pas traiter la capacité théorique d'un oracle comme un score du routeur. Aucune réserve ni promotion.
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py TWIN.npz` sur la banque gelée. Deux sorties identiques : `3cf06e42d1c170852768aeab43d4faa68ca8dca5516b23b4028488821c5bfa40`.