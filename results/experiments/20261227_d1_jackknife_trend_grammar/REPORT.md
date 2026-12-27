# Grammaire de tendance robuste sous retrait J+1

Protocole avant fit 17c98c7b29ef7e7ae9fa589163a2137ba283d6fb. 512 chemins synthétiques et invariances, 130 discordances médiane-Kendall avec égalités théoriques ; deux replays identiques et 48 ajustements. OLS et médianes de pentes sur log-clôtures calculées en flottant ; pas de stabilité numérique affirmée pour pente quasi nulle. Suppression conserve l'horloge d'origine.

| Fenêtre | N | LAST | ENDPOINT | OLS | THEIL-SEN | KENDALL | JACKKNIFE | JOINT | REVERSE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 365 | 44,059 % | 49,856 % | 51,056 % | 49,606 % | 49,606 % | 50,786 % | 50,786 % | 47,866 % |
| 2016–2016 | 366 | 53,068 % | 49,386 % | 51,374 % | 46,941 % | 46,941 % | 50,000 % | 48,342 % | 53,416 % |
| 2017–2017 | 365 | 46,597 % | 49,737 % | 49,829 % | 52,960 % | 50,290 % | 49,552 % | 49,751 % | 55,936 % |
| 2018–2018 | 365 | 55,632 % | 48,348 % | 49,186 % | 48,638 % | 48,638 % | 49,992 % | 50,467 % | 51,289 % |
| 2019–2019 | 365 | 51,005 % | 51,143 % | 52,323 % | 49,892 % | 49,892 % | 51,722 % | 50,792 % | 52,285 % |
| 2020–2021 | 731 | 57,362 % | 53,172 % | 54,070 % | 53,819 % | 53,819 % | 53,270 % | 54,104 % | 47,136 % |

2020–21 JACKKNIFE diffère de OLS sur 105/731 tokens, de REVERSE sur 651. BA 53,270 % vs LAST 57,362 %, borne −7,450 pp ; vs OLS borne −2,799. Supérieur au témoin ordre inversé (borne +2,571 pp), mais aucun gain contre le témoin simple. En toutes fenêtres TEST, zéro différence des signes THEIL-SEN/KENDALL ; néanmoins 2017 les décisions ont des scores différents (52,960 vs 50,290 %) parce que les cellules TRAIN peuvent différer avec les égalités. Une identité du token sur test ne prouve donc pas une identité du modèle ; vérifier l'alphabet et le support TRAIN aussi. Aucun gain transporté, aucune sélection ou promotion après observation, TWIN gelé non apparié, réserve fermée. [Protocole](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).
