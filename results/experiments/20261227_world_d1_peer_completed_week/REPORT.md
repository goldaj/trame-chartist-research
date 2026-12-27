# Semaine UTC close des pairs J+1

Protocole avant fit fd4b13a3accf1253ca680232c8f0da0250584a34. 16 SHA, deux replays identiques et 64 ajustements. Contrôle de l'ancrage et de disponibilité de chaque clôture à t. 343/708 TRAIN selon fenêtre, 365/731 dates de test, respectivement52/104 clôtures hebdomadaires nouvelles. Répétitions quotidiennes d'un état hebdomadaire non indépendantes.

| Cible | Fenêtre | N | PEER vs ROLL | PEER vs WED | LAST | COUNT | PEER-WEEK | ROLL7 | DAILY-WEEK | WED |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019–2019 | 365 | 192 | 210 | 51,005 % | 51,968 % | 52,317 % | 50,341 % | 49,043 % | 51,004 % |
| ETH | 2019–2019 | 365 | 206 | 209 | 56,510 % | 53,396 % | 56,510 % | 55,299 % | 55,207 % | 52,682 % |
| XRP | 2019–2019 | 365 | 192 | 224 | 58,100 % | 56,689 % | 58,997 % | 54,691 % | 53,914 % | 56,395 % |
| LTC | 2019–2019 | 365 | 200 | 223 | 53,709 % | 53,086 % | 53,303 % | 56,051 % | 52,485 % | 49,857 % |
| BTC | 2020–2021 | 731 | 350 | 409 | 57,362 % | 59,011 % | 55,867 % | 51,533 % | 48,065 % | 56,308 % |
| ETH | 2020–2021 | 731 | 367 | 413 | 55,271 % | 55,506 % | 55,159 % | 53,874 % | 55,741 % | 55,271 % |
| XRP | 2020–2021 | 731 | 350 | 401 | 56,684 % | 57,029 % | 55,543 % | 56,684 % | 54,282 % | 56,684 % |
| LTC | 2020–2021 | 731 | 373 | 439 | 53,245 % | 51,533 % | 52,480 % | 52,098 % | 52,847 % | 53,245 % |

BTC 2020/21 : PEER-WEEK 55,867 % vs LAST 57,362 %, COUNT 59,011 %, borne −4,599 pp vs COUNT. 350/731 états discordants vs glissant et409 vs ancrage mercredi ; DAILY-WEEK 48,065 %. OWN-WEEK exact LAST. XRP PEER-WEEK 58,997 % en2019, borne −0,727 pp vs LAST ; 55,543 % en 2020/21, aucun transport. Pas de preuve d'avantage de la mémoire hebdomadaire des pairs malgré les différences de tokens. Aucun nouveau choix de jour d'ancrage, aucune conclusion de rentabilité, TWIN gelé non apparié, réserve fermée. [Protocole](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).
