# H1-483 VENUERANK — positions relatives entre Binance et Bitstamp
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/venuerank_h1.py) · [Agrégats](metrics.json)

L'écart moyen absolu des positions dans les fourchettes respectives est de 8,25 points de position aux mêmes instants, contre 34,06 avec Binance décalé d'une heure. 10,15 % des paires synchrones ferment dans des moitiés opposées. La représentation ne compare pas directement les cours USD et USDT.

| Bras | Exactitude équilibrée | Brier | Décisions modifiées vs CUT |
|---|---:|---:|---:|
| Positions synchrones | 55,614 % | 0,245625 | 396 |
| Binance retardé d'une heure | 55,593 % | 0,245634 | 491 |
| Positions séparées | 55,572 % | 0,245623 | 364 |
| CUT | 55,714 % | 0,245642 | 0 |

43 800 origines, couverture commune de 37 767, dont 36 726 ajustées. Écart vs CUT −0,101 point, IC 95 % par mois [−0,185 ; −0,016] point. Petit écart nominal contre les positions séparées (+0,041 point), dont la borne corrigée reste négative. Aucun gain directionnel établi. Réserve 2022–26 fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/venuerank_h1.py exotic483/a`. Fixtures et hachages de l'archive vérifiés. Deux répétitions exactes ; SHA-256 agrégat `b304b72b8b7c929d28ad50edf4a56074e0c8dfe655320182227b07bcc437fce1`, archive privée `0460186058ca54a7015a33be06101ced055c96b8312708d584ae8e2d60a3a24a`.
