# J+1 — Le franchissement sur 48 heures n’améliore pas TWIN

Seuil d’aire double **44**, ajusté sur 328 fenêtres communes 2020. En 2021, 165/172 fenêtres d’entrée complètes, le reste garde TWIN au score. Deux dates seulement présentent le cas où le seuil est franchi alors que l’aire terminale est exactement nulle (une par semestre).

| Direction | S1 2021, 181 j | S2 2021, 184 j |
|---|---:|---:|
| TWIN local | **56,949 %** | **54,477 %** |
| Deux sommes de signes | 48,791 % | 49,273 % |
| Aire terminale | 50,965 % | 50,183 % |
| Première boucle | 49,933 % | 48,255 % |
| Première boucle, axe ETH/BTC retardé de 48 h | 49,029 % | 52,679 % |

Le bras principal perd **7,02 et 6,22 points** face à TWIN. En S1 l’intervalle mensuel de cette différence (−11,62 à −3,54 points) est entièrement négatif ; en S2 il est plus large. Le Brier monte à 0,25238 / 0,25195, contre 0,24949 / 0,25032 pour TWIN. La première boucle n’améliore ni l’aire terminale ni le témoin retardé de façon stable. Essai négatif, sans retoucher la taille de fenêtre sur ce lot.

Cibles à minuit UTC, une heure de garde sur les deux canaux, contrôle de troncature causale et précontrôle UTC passés. Aucun accès à la réserve. Rejeu sous verrou D1, un fil : `PYTHONPATH=. python check.py parent.py base.py feed.py dossier_ETHBTC`. [Parent H1 épinglé](../20261215_h1_oriented_btc_eth_flow_prefix/check.py) · [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
