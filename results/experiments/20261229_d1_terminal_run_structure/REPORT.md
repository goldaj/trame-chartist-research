# Structure des séries terminales J+1

[Préenregistrement](PREREGISTRATION.md) · [Code](run.js) · [Agrégats](metrics.json)

**Résultat négatif.** 264/264 BA parent reproduites exactement, 48 nouvelles évaluations, 27 338 fixtures et 116 contrôles de préfixe. Deux reprises identiques : 10214 et 9930 ms. 312 scores/rejeux au total, sans compter deux fois la répétition de reproductibilité. Données Bitstamp 2012–2021 seulement, réserve fermée. Même estimateur TRAIN seul et même bootstrap circulaire 1 000 blocs (longueur 30 jours). Les bornes de différence sont en points de pourcentage.

| Fenêtre | LAST | COUNT8 | RUN | TRANS | RUN-COUNT | RUN-TRANS | ROT | LAG7 | T-LAG7 | CAP3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 44,059 | 55,274 | 46,648 | 51,340 | 53,196 | 50,376 | 48,195 | 50,404 | 49,181 | 46,864 |
| 2016–2016 | 46,932 | 54,954 | 47,592 | 49,194 | 55,183 | 48,617 | 46,218 | 45,852 | 49,130 | 46,703 |
| 2017–2017 | 53,403 | 49,180 | 47,009 | 53,313 | 48,211 | 50,886 | 48,946 | 51,325 | 51,590 | 46,933 |
| 2018–2018 | 55,632 | 51,347 | 50,530 | 55,659 | 48,760 | 49,148 | 55,325 | 51,732 | 50,915 | 51,410 |
| 2019–2019 | 48,995 | 50,239 | 49,446 | 52,799 | 48,630 | 54,345 | 54,013 | 48,693 | 50,141 | 49,364 |
| 2020–2021 | 57,362 | 52,992 | 48,738 | 48,853 | 52,701 | 49,607 | 51,509 | 54,966 | 50,366 | 50,102 |

### 2020–2021, 731 cibles

| Bras | BA | Borne absolue | Borne vs LAST | Borne vs COUNT | R0/D0 | R1/D1 |
|---|---:|---:|---:|---:|---:|---:|
| RUN | 48,738 | 46,072 | -12,258 | -7,389 | 33/149 | 130/60 |
| TRANS | 48,853 | 45,564 | -13,317 | -7,630 | 88/102 | 83/134 |
| RUN-COUNT | 52,701 | 49,780 | -9,126 | -3,211 | 61/82 | 86/98 |
| RUN-TRANS | 49,607 | 46,871 | -11,835 | -6,550 | 81/95 | 85/130 |
| RUN-ROT | 51,509 | 48,245 | -9,769 | -4,850 | 23/108 | 91/36 |
| RUN-LAG7 | 54,966 | 51,911 | -4,538 | -1,726 | 11/37 | 35/23 |
| TRANS-LAG7 | 50,366 | 47,667 | -10,173 | -6,262 | 45/110 | 105/83 |
| RUN-CAP3 | 50,102 | 47,616 | -11,357 | -6,115 | 29/156 | 145/51 |

Le code RUN diffère du témoin rotation sur 524/731 origines et du retard sur 464/731. Les huit bras ont huit vecteurs de décision distincts dans chacune des six fenêtres. La distinction structurelle est donc réelle, mais n'apporte pas de précision robuste. Le meilleur bras récent parmi les huit est précisément le témoin retardé RUN-LAG7 (54,966 %, contre 57,362 % LAST). RUN-COUNT 2016 (55,183 %) bat nominalement RUN et les témoins, mais sa borne vs COUNT est −3,428 points ; pas de transport. 6/48 bornes positives LAST ; 0/48 positives contre LAST et COUNT, 0/48 BA ≥60 %. Aucune promotion ni retouche. Les séries de signes ne sont pas les séries d'erreurs du routeur ; leur intérêt prédictif n'est pas établi sur ce support.
