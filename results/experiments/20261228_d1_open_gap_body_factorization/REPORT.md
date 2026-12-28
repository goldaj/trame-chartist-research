# Écart d'ouverture J+1 : le signe du gap remplace le corps, sans prédiction robuste

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 60 évaluations, 1 176 fixtures exactes, 12/12 parités avec LAST et REL-DIRECT du lot factorisation précédente. Source BTC/USD Bitstamp D1 2012–21, amorce3 commune, pas de prix futur.

| Fenêtre | LAST | GAP | BODY | JOINT | REL-RANGE | RANGE-JOINT | LAG-GAP-FRESH-BODY |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 50,141 % | 43,760 % | 49,859 % | 50,141 % | 50,141 % | 48,415 % |
| 2016 | 53,068 % | 48,828 % | 52,592 % | 48,828 % | 48,828 % | 48,828 % | 52,042 % |
| 2017 | 46,597 % | 51,020 % | 47,042 % | 51,020 % | 49,620 % | 51,020 % | 49,349 % |
| 2018 | 55,632 % | 54,014 % | 55,632 % | 54,014 % | 52,913 % | 54,014 % | 47,156 % |
| 2019 | 51,005 % | 50,538 % | 51,005 % | 50,538 % | 53,176 % | 50,538 % | 51,539 % |
| 2020–21 | 57,362 % | 53,220 % | 57,362 % | 53,220 % | 49,313 % | 53,220 % | 53,461 % |

2020/21 : 313 écarts négatifs, 56 nuls, 362 positifs. Aucun gap supérieur à un quart de range (675 écarts non nuls tous dans cette classe) ; 341 jours gap et corps opposés, seulement 3 gap dominant. Donc REL-RANGE ne dispose essentiellement que de l'indicatrice d'écart nul, et fait 49,313 % vs LAST57,362 %, −83 réponses nettes. BODY et DOMINANCE reproduisent exactement LAST, **JOINT et RANGE-JOINT reproduisent GAP** sur les 731 dates (comparaisons exactes vsGAP), 53,220 %, −40 net, borne−6,736 pp. En2017 le signe GAP 51,020 vs46,597 %, +15 net et borne+.228 pp ; ne se transporte pas. Les fenêtres directionnelles H1 étaient différentes (gap supérieur au quart du range plus souvent, JOINT alias BODY, non GAP). Ce contraste reste descriptif, ne prouve ni spread ni mécanisme. Amorce3 change la référence 2018 comparée aux anciennes familles amorce19 ; tous les bras appariés ici.

Pas de promotion ni réserve ouverte. Code et agrégats seulement, CUT/TWIN descriptifs non appariés.
