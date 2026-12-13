# D1 · Le transfert PAXG → BTC est positif sur ce lot, sans confirmation

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py) · [Empreintes et agrégats](metrics.json). Spot Binance, **68 origines TRAIN et 132 jours appariés** sur le second semestre 2021, cotations natives et garde de 23 h UTC. Quatre bougies de durée irrégulière par paire rejetées ; pas d’interpolation. Contrôles de mutation de la clôture de minuit et précontrôle UTC réussis.

| Cible | Indicateurs locaux | Grammaire locale | Grammaire formée sur l’autre paire | BTC exprimé en PAXG, même cible BTC/USDT |
|---|---:|---:|---:|---:|
| BTC/USDT | 52,987 % | 51,425 % | **58,042 %** | 47,656 % |
| PAXG/USDT | 51,111 % | 50,278 % | 53,750 % | — |

PAXG → BTC : **+5,055 points** vs les indicateurs locaux, mais IC 95 % par blocs **[−4,167 ; +13,208]** et Brier 0,245752 vs 0,251949. Transfert inverse : +2,639 points **[−3,705 ; +10,527]**. Les deux marchés ont des sens différents **60/132** jours. Diviser le prix BTC par PAXG, sans toucher à la cible BTC/USDT, ne retrouve pas le gain descriptif du transfert.

**Décision.** Examiner stabilité par blocs et contre d’autres sources de préapprentissage à dates et capacités égales avant de parler de généralisation. Ce lot est court, déjà exploré historiquement pour BTC, et ne bat pas un repère Bitstamp apparié : ne pas comparer 58,042 % à 54,521 % TWIN sur cinq années. Rien n'est promu et le seuil 60 % n'est pas atteint. Aucun résultat individuel publié, réserve fermée.
