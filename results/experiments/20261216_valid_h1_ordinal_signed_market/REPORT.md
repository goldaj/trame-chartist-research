# VALID — Le découpage ordinal se transfère à l’échelle, pas à la prévision de direction
Deux lots BTC Bitstamp de 17 519 heures, entraînement sur 8 760 heures de 2017, même cible H+1. Toutes les frontières de rang restent identiques après asinh. On garde l’âge, la longueur et le sens du dernier segment fermé avant la prévision.

| Découpage en ligne | 2018–19 | 2020–21 |
|---|---:|---:|
| CUT local | **57,27 %** | **55,31 %** |
| Sortie du canal ordinal | 56,72 % | 55,00 % |
| Changement d’amplitude | 56,96 % | 54,94 % |
| Clôture toutes les 3 h | 57,04 % | 54,92 % |

Le rang corrige 538 et 747 prévisions mais en dégrade 630 et 776 ; IC appariés par semaines **[−0,95 ; −0,17]** et **[−0,73 ; +0,12] points** vs CUT. Le passage à l’entraînement en ligne ne suffit pas à faire mieux, même s'il améliore l'ordinal figé sur les deux lots. La fréquence des frontières diffère entre bras (durée médiane 1/2/3 h), ce test porte donc sur les règles complètes, pas sur l'effet de la forme seule à durée égale.

Conserver l’ordinal comme option d'encodage stable, pas comme règle directionnelle validée. Aucun accès à la réserve.

[Fixture préalable](../20261216_gram_order_signed_transfer/REPORT.md) · [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
