# J+1 · Même l'oracle à changements rares doit battre un témoin

[Protocole avant score](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 16 points de courbe oracle réelle, 2 plafonds libres, 240 courbes de contrôle (1 920 points de budget, non indépendants), 2 rejeux identiques, 329 fixtures dont 320 comparaisons DP/énumération, 116 préfixes. 7 experts entraînés avant chaque TEST, identiques au lot OHLCV ; aucune nouvelle stratégie causale. BA optimisée avec les réponses connues, changement possible à chaque date.

| TEST | Budget de changements | Oracle réel | Moy. synchrone | q95 synchrone | Moy. indépendant | q95 indépendant | Indépendant ≥ réel /60 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2019 | 0 | 54,714 | 52,632 | 55,442 | 53,720 | 57,520 | 17 |
| 2019 | 1 | 59,366 | 56,187 | 58,667 | 57,540 | 60,894 | 11 |
| 2019 | 2 | 61,475 | 58,703 | 61,191 | 60,017 | 63,287 | 10 |
| 2019 | 4 | 63,370 | 61,256 | 63,302 | 63,087 | 65,780 | 27 |
| 2019 | 8 | 66,861 | 64,861 | 66,677 | 67,197 | 69,436 | 35 |
| 2019 | 16 | 71,347 | 69,931 | 71,546 | 72,971 | 75,036 | 52 |
| 2019 | 32 | 77,213 | 76,574 | 78,659 | 81,033 | 82,831 | 60 |
| 2019 | 64 | 84,825 | 85,022 | 86,753 | 90,322 | 92,388 | 60 |
| 2020–2021 | 0 | 57,362 | 57,362 | 57,362 | 57,362 | 57,362 | 60 |
| 2020–2021 | 1 | 58,385 | 58,293 | 59,204 | 58,290 | 59,011 | 21 |
| 2020–2021 | 2 | 60,104 | 59,671 | 60,781 | 59,973 | 61,158 | 18 |
| 2020–2021 | 4 | 62,206 | 61,350 | 62,617 | 61,844 | 62,834 | 17 |
| 2020–2021 | 8 | 64,210 | 63,766 | 64,869 | 64,502 | 65,537 | 40 |
| 2020–2021 | 16 | 67,397 | 67,195 | 68,889 | 68,390 | 69,714 | 55 |
| 2020–2021 | 32 | 72,180 | 72,139 | 74,258 | 73,956 | 75,137 | 60 |
| 2020–2021 | 64 | 77,868 | 78,665 | 80,705 | 81,662 | 82,838 | 60 |

Sur 2020–21, deux changements suffisent rétrospectivement à dépasser 60 % (**60,104 %**), mais 12/60 témoins synchrones et 18/60 indépendants égalent ou dépassent ce plafond. Avec 8 changements, le témoin indépendant moyen dépasse le réel (64,502 vs 64,210) ; avec 64 changements, le réel77,868 % perd aux témoins moyens78,665/81,662 %. Ainsi, la rareté des changements ne suffit pas à démontrer leur valeur informative. En 2019, deux changements font61,475 % vs58,703/60,017 témoins moyens ; q95 indépendant63,287 %, et 10/60 le dépassent. Aucun transport du contraste. Plafond libre 88,864/91,240, toujours non prédictif.

Le témoin synchrone conserve dépendance mutuelle entre experts et leur séquence temporelle, mais détruit leur alignement avec cible et LAST. Le témoin indépendant fait de même séparément et peut augmenter la diversité ; aucun des deux n'est une hypothèse exacte de hasard financier, ce sont contrôles de multiplicité. Les décalages circulaires ne sont pas des décisions causales. Ne pas traiter les 240 courbes comme des modèles ou des preuves indépendantes. La suite doit tester la **prévisibilité des transitions en temps réel**, par CAL séparée et contre contrôles de budget. Aucun score 60 % confirmé ; réserve fermée.
