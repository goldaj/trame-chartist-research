# GRAM — Trois états suffisent à certifier le résultat d’un lot non ordonné

Pour des incréments entiers ±1 (ou zéro) et une barrière d’amplitude au moins 2, le compte des positifs/négatifs suffit à déterminer **l’ensemble** des premières issues possibles, pas l’ordre réel. Vérification exhaustive : **0 divergence sur 675 configurations** (7 665 mots avec point de départ), dont **52** permettent à la fois première hausse, première baisse ou aucune touche, et **30** garantissent la clôture mais pas son sens.

Justification : pour une touche haute possible, placer tous les positifs d'abord maximise la hausse avant toute baisse ; symétriquement pour une touche basse. La possibilité de rester ouvert exige que le point final soit intérieur. Réciproquement, depuis un point intérieur, consommer des paires +/− dans l’ordre qui garde le premier pas intérieur : une telle direction existe pour ces barrières. On revient au même point, puis on consomme le reliquat de même signe jusqu’au point final intérieur. Les incréments nuls ne changent rien.

Un parseur peut donc retenir un certificat de clôture sans cause, ou garder ouvert et clos comme deux possibilités, avec plusieurs événements qui arrivent au même timestamp. Applicable à des lettres unitaires, pas directement à des montants arbitraires. La preuve concerne l’existence d’un ordre et non une fréquence ni un signal de marché.

[Protocole](PROTOCOL.md) · `python run.py` reproduit le test exhaustif. Aucun score BTC.