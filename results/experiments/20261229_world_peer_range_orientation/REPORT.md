# Orientation collective des plages de prix — J+1

29 décembre 2026 01 h 33. [Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json), commit préalable `b44ff3b222807b67a4d9879ef86fdf771e8f4322`. 16/16 SHA256 vérifiés ; 441 fixtures, deux sorties identiques. 184/441 relations d'orientation diffèrent du signe du déplacement du milieu. 64 évaluations, 4 actifs et deux fenêtres sur les mêmes calendriers, sans nouvel accès aux données.

| Actif / fenêtre | LAST | COUNT | PREV | RANGE | MID | WIDTH | LAG | JOINT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 % | 51,968 % | 51,289 % | 52,201 % | 54,149 % | 47,049 % | 52,900 % | 49,629 % |
| BTC 2020–21 | 57,362 % | 59,011 % | 54,690 % | 53,847 % | 57,153 % | 57,236 % | 55,438 % | 53,599 % |
| ETH 2019 | 56,510 % | 53,396 % | 51,535 % | 56,049 % | 53,140 % | 48,165 % | 48,447 % | 55,099 % |
| ETH 2020–21 | 55,271 % | 55,506 % | 53,793 % | 52,357 % | 53,999 % | 55,271 % | 52,573 % | 54,290 % |
| XRP 2019 | 58,100 % | 56,267 % | 57,081 % | 54,555 % | 59,495 % | 54,095 % | 50,204 % | 54,238 % |
| XRP 2020–21 | 56,684 % | 57,538 % | 54,203 % | 53,928 % | 56,166 % | 57,115 % | 54,386 % | 54,985 % |
| LTC 2019 | 53,709 % | 54,332 % | 51,134 % | 53,709 % | 55,465 % | 53,191 % | 47,327 % | 56,682 % |
| LTC 2020–21 | 53,245 % | 51,533 % | 53,669 % | 51,041 % | 52,095 % | 52,046 % | 53,535 % | 51,871 % |

| Actif / fenêtre | RANGE ≠ MID | RANGE ≠ COUNT | RANGE ≠ LAG | RANGE vs COUNT : réparées / nuisances | Borne inférieure 95 % (pp) |
|---|---:|---:|---:|---:|---:|
| BTC 2019 | 193/365 | 251/365 | 304/365 | 32/31 | -2,732 |
| BTC 2020–21 | 334/731 | 475/731 | 585/731 | 111/148 | -8,825 |
| ETH 2019 | 198/365 | 250/365 | 302/365 | 58/51 | -1,935 |
| ETH 2020–21 | 344/731 | 481/731 | 597/731 | 108/126 | -6,198 |
| XRP 2019 | 186/365 | 246/365 | 299/365 | 72/85 | -7,292 |
| XRP 2020–21 | 325/731 | 461/731 | 588/731 | 82/105 | -5,976 |
| LTC 2019 | 181/365 | 250/365 | 301/365 | 55/57 | -3,640 |
| LTC 2020–21 | 360/731 | 493/731 | 585/731 | 125/125 | -3,910 |

**Conclusion.** Sur BTC 2020–21, la géométrie collective apporte 475/731 votes différents du compte des clôtures, 334/731 du milieu et 585/731 du retard. Mais RANGE 53,847 % contre COUNT 59,011 % (111 réparations, 148 nuisances, borne −8,825 pp). MID 57,153 %, JOINT 53,599 %, WIDTH 57,236 %, aucun gain robuste. XRP MID 59,495 % en 2019 paraît meilleur mais sa borne −0,833 pp vs COUNT et −1,955 pp vs LAST ne permettent pas de conclure ; 2020–21 56,166 % contre COUNT 57,538 %. LTC JOINT 56,682 % en 2019, bornes négatives face aux deux témoins, puis 51,871 %. Pas de transport. Les calendriers partagés ne sont pas quatre réplications indépendantes.

La nouvelle information de forme n'est donc pas une nouvelle information prédictive utile dans ces fenêtres. Le résultat ne recommande pas un seuil choisi après coup. Pas d'usage du bot, pas de performance en production, réserve fermée, aucune redistribution par origine.
