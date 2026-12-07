# H1-388 PREANCHOR — ancre de hauteur avant 2017

[Protocole](../../../research/s3r_exotic/PROTOCOL_388_PREANCHOR.md) · [Code](../../../research/token_grammar/preanchor_h1.py) · [Mesures](metrics.json)

Les deux pages [Esplora 439 996](https://blockstream.info/api/blocks/439996) et [Esplora 440 006](https://blockstream.info/api/blocks/440006) donnent 20 en-têtes en chaîne. Les sept temps médians concordent avec la médiane des onze en-têtes concernés. Hauteur **440 000**, phase **20 000** depuis le précédent multiple de 210 000 ; heure d'en-tête **22 novembre 2016, 01 h 25 min 04 s UTC**. L'éligibilité de travail après six successeurs et marge d'une heure est **03 h 06 min 18 s UTC**, pas une preuve d'heure de réception. Trois vérifications sur fixtures, deux sorties identiques.

Cela évite de calibrer une ancre rétrospectivement sur le halving 2020. Pour un état de hauteur continu, ancrer à une frontière quotidienne connue, vérifier heure de disponibilité et agrégation des comptes de blocs, puis tester la cohérence contre plusieurs repères. Aucun ajustement ni cohorte BTC consultée, réserve fermée.
