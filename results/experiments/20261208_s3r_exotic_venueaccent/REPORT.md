# H1-490 VENUEACCENT — volumes accentués sur deux places
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/venueaccent_h1.py) · [Agrégats](metrics.json)

Les deux places dépassent ensemble 1,5 fois leur propre volume médian de référence dans 16,48 % des paires, contre 11,35 % quand Binance est décalé d'une heure. Les accents sur une seule place passent de 17,59 % à 27,85 % avec le décalage. Paires issues de fenêtres qui se chevauchent ; il ne s'agit pas de journées ou d'annonces indépendantes.

| Bras | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| Accents synchrones | 55,609 % | 0,245641 | 423 |
| Accents décalés | 55,603 % | 0,245635 | 477 |
| Marges seules | 55,645 % | 0,245633 | 277 |
| CUT | 55,714 % | 0,245642 | 0 |

43 800 origines, couverture commune de 37 767, dont 36 726 ajustées. Écart vs CUT −0,105 point, IC 95 % par mois [−0,195 ; −0,021] point. Aucun avantage établi sur le témoin décalé ou les marges. La synchronisation des volumes est observable mais ne suffit pas à prévoir le signe. Réserve fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/venueaccent_h1.py exotic490/a`. Fixtures et hachages de l'archive vérifiés. Deux répétitions exactes ; SHA-256 agrégat `bad5dc03381c29f6bb2fc5c77b3a0838f5efa9e125a4b06b34b769ee5487bb23`, archive privée `ae0ba3e61d3030b5d1700b5a1ff826028d483a730e8a2692037c0d2de2aa50a2`.
