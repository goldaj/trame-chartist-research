# Équilibrage préquentiel des pairs : deux décisions suffisent à perdre la borne positive

[Protocole avant score](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 160 scores (112/112 BA historiques reproduites exactement, 48 nouveaux), 8 oracles repris, 16 SHA, 2 305 contrôles synthétiques dont 2 048 nouveaux (mutations futures, retards et moitiés CAL), 184 préfixes, deux replays octet pour octet identiques. SHA sortie d'exécution f36e41e74104802314d571261eb754ffeedd03f3a14137aba2f6617b8159ef38. Même orientation UTC, même base et donneur, même seuil ; aucun retune.

| Actif / fenêtre | LAST | EXACT-RAW | ONLINE | DELAY1 | DELAY7 | DELAY30 | CAL-EARLY | CAL-LATE | CLASS-DELAY7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 51,521 | 51,022 | 51,022 | 50,789 | 50,440 | 51,471 | 50,240 | 51,022 |
| BTC 2020–21 | 57,362 | 58,094 | 58,891 | 58,615 | 58,615 | 58,591 | 59,072 | 58,762 | 58,741 |
| ETH 2019 | 56,510 | 54,404 | 55,031 | 55,296 | 55,354 | 55,599 | 54,805 | 55,070 | 55,315 |
| ETH 2020–21 | 55,271 | 56,141 | 56,404 | 56,279 | 56,127 | 56,127 | 56,376 | 56,197 | 56,404 |
| XRP 2019 | 58,100 | 54,367 | 55,407 | 55,113 | 55,626 | 55,920 | 56,357 | 56,953 | 55,113 |
| XRP 2020–21 | 56,684 | 56,908 | 57,433 | 57,433 | 56,998 | 57,692 | 57,060 | 58,019 | 57,433 |
| LTC 2019 | 53,709 | 52,740 | 54,407 | 54,129 | 54,407 | 54,407 | 52,500 | 54,955 | 54,407 |
| LTC 2020–21 | 53,245 | 53,075 | 53,661 | 53,661 | 53,532 | 53,547 | 53,920 | 53,547 | 53,661 |

**BTC 2020/21 :** nominal 58,891 % (27R/16D, borne +0,178 pp face à LAST). Retarder les retours d'un ou sept jours donne 58,615 % et seulement deux choix différents mais borne −0,185 pp vs LAST ; retarder seulement les effectifs de classe de sept jours modifie un seul choix (58,741 %, borne −0,106). Retarder de 30 jours donne 58,591 % (8 décisions différentes). Demi-CAL ancienne 59,072 % avec 19 décisions différentes (38R24D vs LAST, borne −0,172 pp) ; demi-CAL récente 58,762 % (12 différences, borne +0,175). Les deux moitiés sont des perturbations annoncées, pas des candidats choisis ; aucune ne bat significativement le bras nominal ou ses témoins plus forts. Les sept contrôles BTC (nominal plus six perturbations) restent sous une borne positive contre PEER et EXACT-RAW. Aucun gain transporté en 2019.

ETH : certains écarts contre LAST restent positifs sur 2020/21, aucun ne dépasse PEER 57,646 % ; échec 2019. XRP : CAL-LATE récent 58,019 %, borne +0,062 vs LAST mais −0,040 vs nominal, et sous LAST en 2019. LTC : un écart brut 2019 avec CAL-LATE ne se transporte pas. Une variation de 0 à quelques bascules dans les retards ne signifie pas une confirmation : la marge de preuve initiale est très faible. Ne pas sélectionner une moitié CAL après les scores ; garder nominal comme diagnostic exploratoire, pas promotion. Aucun score de réserve ni conseil financier. Voir commandes et empreintes d'entrée du parent ; `python run.py` avec mêmes six racines d'archives qualifiées.
