# D1-835 · QUOTEFLIP
Quand la performance d’ETH est exprimée en dollars plutôt qu’en BTC, son rang relatif s’inverse-t-il face à un seul des deux autres actifs ? Le premier préfixe qui répond oui ferme le token. Le prix ETH/USD est **synthétique**, produit de BTC/USD et ETH/BTC ; PAXG reste coté en USDT, pas en USD. Le BTC entre mécaniquement dans la conversion, ce qui empêche d’interpréter l’inversion comme une information indépendante du BTC. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/quoteflip_d1_835.py) · [Agrégats](metrics.json).

Sur **275 jours communs** en 2021, **48,720 %** contre **56,345 %** TWIN, écart **−7,625 points** (IC par mois [−13,351 ; −0,799]). Les témoins font également moins bien que TWIN, mais nettement mieux au point estimé : **54,181 %** avec ETH pris une semaine plus tôt, **54,165 %** sans coupe au premier préfixe. La double inversion ne réunit que 34 fermetures TRAIN, sous le seuil 40, donc ses prévisions sont celles de TWIN et non les résultats d’un ajustement. La perte logarithmique du candidat est 1,01170 contre 1,00155 bit/origine pour TWIN.

242 fermetures sur 275 jours contre 235 avec ETH retardé ; dans le premier cas 120 touchent la comparaison avec BTC et 122 l’or PAXG, médiane deux jours. Un mécanisme fréquent, mais défavorable dans ce lot. Ce test n’est ni une mesure d’ETH/USD tradé ni une validation économique d’une corrélation entre actions, or et crypto.

Deux replays CPU identiques octet pour octet ; données et prévisions individuelles non publiées, réserve 2022–26 fermée.
