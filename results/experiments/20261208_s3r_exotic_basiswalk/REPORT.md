# H1-629 BASISWALK — deux places sortent-elles puis reviennent-elles ensemble ?

[Protocole](PROTOCOL.md) · [Mesures et empreintes des archives](metrics.json) · [Outil](../../../research/token_grammar/basiswalk_h1.py)

La dérive cumule les différences de rendements horaires Bitstamp BTC/USD et Binance BTC/USDT après normalisation dans chaque place. Ce n'est pas un spread d'arbitrage : les unités de cotation diffèrent et on ne mesure ni latence ni prix exécutable. Le témoin déplace ensemble les deux trajectoires, ne cassant pas l'appariement horaire des rendements entre elles mais déplaçant l'ordre dans la phrase. La fixture montre qu'un changement d'ordre peut changer les retours avec les mêmes marges et vérifie l'absence de fuite.

Les 36 611 heures ajustées portent au moins un retour dans 25 158 cas (68,7 %). 29 958 signatures et **521 décisions** diffèrent du témoin.

| Bras | Même support | Panel entier (43 800 origines) |
|---|---:|---:|
| Retours et cohérence | 55,938 % | 55,543 % |
| Ordre décalé | 55,962 % | 55,563 % |
| Retours sans cohérence | 55,944 % | 55,548 % |
| Marges seules | 55,964 % | 55,565 % |
| CUT | 56,143 % | 55,714 % |

À support égal : −0,205 point face à CUT, IC mensuel 95 % [−0,390 ; −0,026]. Brier nominal 0,245094 contre 0,245160 CUT, mais le témoin est meilleur (0,245059). La structure inter-places ne donne aucun gain de direction. Deux replays exacts ; aucune réserve.
