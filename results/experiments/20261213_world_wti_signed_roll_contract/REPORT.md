# WORLD · WTI négatif : le signe d’un rendement peut s’inverser artificiellement

Sur les trois règlements d’avril 2020, [contrat proche EIA](https://www.eia.gov/dnav/pet/hist/rclc1d.htm) et [deuxième contrat EIA](https://www.eia.gov/dnav/pet/hist/rclc2d.htm) ne racontent pas la même chose. Le 21 avril, dernière séance du contrat mai, celui-ci **remonte de 47,64 $/baril** tandis que juin **baisse de 8,86 $/baril**. Le [CME confirme le règlement final de mai à 10,01 $](https://www.cmegroup.com/education/articles-and-reports/why-cushing-matters-a-look-at-the-wti-benchmark) ; ne pas relier mai à la série de premier rang après son expiration.

| Règle de lecture, 20 → 21 avril | Mai | Juin |
|---|---:|---:|
| Écart signé, dollars/baril | +47,64 | −8,86 |
| Écart relatif au règlement initial du 17 avril, strictement positif | +260,76 % | −35,40 % |
| Écart / règlement de la veille | **−126,60 % (signe inversé)** | −43,37 % |
| Log de prix, puis différence | indéfini | défini |

Le 20, l'écart de règlement **juin moins mai** atteignait **58,06 $/baril** ; ce n’est ni un rendement ni un mouvement du Brent ou du spot. Le [CME prévoyait déjà la possibilité de prix négatifs en avril](https://www.cmegroup.com/notices/clearing/2020/04/Chadv20-160.html), donc ne pas les gommer comme valeurs invalides. Garder identité du produit et de l’échéance, type de prix, signe du niveau, drapeau de passage d’échéance et variation signée à échelle positive fixée avec le passé. Si une transformation log est utilisée pour d’autres actifs, laisser ce bras WTI indisponible plutôt que prendre la valeur absolue. La restitution EIA est journalière ; aucun horodatage de réception n’est attesté pour un test H+1. Une fixture de cohérence, aucun score BTC et réserve fermée. [Protocole](PROTOCOL.md) · [Code](replay.mjs) · [Agrégats](metrics.json).
