# Horloge adaptative au volume J+1

Protocole avant fit 7d224dcd13fafc31f5a7aeeddc05ba5222f80175. 70 fixtures de préfixe, échelle et volume constant = FIX4, plus choc de volume ; deux replays identiques et 42 ajustements exploratoires. Budget quatre fois médiane haute des huit volumes clos avant départ, fixé jusqu'à fermeture ; cap16, fallback fixe4 si budget nul. Pas de coupe dans une bougie, les volumes sont agrégés et n'indiquent pas le sens des ordres. Amorçage t26 commun (LAST2016/18 peut s'inverser par rapport aux pilotes t7/8).

| Fenêtre | N | Émissions volume/lag/fixe | LAST | VOLUME | OPEN-AGE | FIX4 | LAG | CLOSED-SIGN | CLOSED-LENGTH |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 365 | 79/79/91 | 44,059 % | 49,092 % | 51,932 % | 50,191 % | 58,067 % | 48,808 % | 47,896 % |
| 2016–2016 | 366 | 80/79/92 | 46,932 % | 51,593 % | 54,112 % | 51,493 % | 54,487 % | 51,355 % | 51,319 % |
| 2017–2017 | 365 | 79/80/91 | 46,597 % | 53,230 % | 53,201 % | 53,034 % | 48,364 % | 54,938 % | 54,938 % |
| 2018–2018 | 365 | 80/80/91 | 44,368 % | 51,880 % | 50,520 % | 50,841 % | 50,709 % | 52,964 % | 52,964 % |
| 2019–2019 | 365 | 78/78/91 | 51,005 % | 51,053 % | 49,874 % | 51,321 % | 49,778 % | 52,252 % | 53,980 % |
| 2020–2021 | 731 | 161/161/183 | 57,362 % | 51,843 % | 49,233 % | 51,252 % | 52,539 % | 49,484 % | 49,143 % |

2020–21 161/161/183 émissions, mais 535/731 symboles du volume discordants du fixe et546/731 du retard. VOLUME 51,843 %, LAST 57,362 %, borne −9,163 pp ; VOLUME n'améliore ni FIX4 ni LAG robustement. LAG-VOLUME 58,067 % en 2015 (borne +6,504 pp vs LAST/+2,030 vs FIX4) retombe 52,539 % en 2020/21. Ne pas sélectionner le retard après lecture ; le changement d'horloge est réel, pas une preuve de prévisibilité. TWIN gelé non apparié, réserve fermée, pas de promotion. [Protocole](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).
