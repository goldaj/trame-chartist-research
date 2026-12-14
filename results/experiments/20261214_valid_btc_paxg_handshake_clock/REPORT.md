# BTC–PAXG : fabriquer un ordre dans une même heure triple les confirmations

8 734 heures avec rendements consécutifs sur les deux places en 2021 ; 4 248 heures dépassent le seuil absolu de 10 pb dans les deux séries.

| Horloge | Émissions | Avec une étape au même horaire | Signature strictement identique au cas causal |
|---|---:|---:|---:|
| Trois heures distinctes | 328 | 0 | 328 |
| BTC puis PAXG si ex æquo | 1 042 | 713 | 228 |
| PAXG puis BTC si ex æquo | 979 | 929 | 50 |

Les deux sérialisations arbitraires ne conservent **que 40 mêmes signatures**. Un changement d’ordre déplace ou consomme aussi des états en attente ; les 328 stricts ne forment pas nécessairement un sous-ensemble des bras arbitraires. La majorité des émissions de ces bras ne prouve donc pas trois étapes séparées. La clôture horaire ne certifie pas l’ordre réel de réception. Ne pas traiter PAXG/USDT comme spot or en USD. Aucun apprentissage ou résultat directionnel.

Rejeu : placer l’[outil de lecture BTC](../20261214_h1_reentry_content_at_equal_mask/h1_reentry_content_at_equal_mask.py) à côté du [script](valid_btc_paxg_handshake_clock.py). [Protocole](PROTOCOL.md) · [Mesures](metrics.json).