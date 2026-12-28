# Frontière par stabilité de retrait d'une variation J+1

**La nouvelle règle produit réellement des tokens différents, mais ne se transporte pas.** La somme N garde son signe quel que soit le retrait d'une variation si N>max(w) pour N>0 ou N<min(w) pour N<0. Avec N=0, la règle de robustesse stricte échoue. Le test ne remplace jamais une variation réelle et ne suppose aucun effet causal du retrait sur le marché.

[Protocole](PROTOCOL.md) épinglé à `bc5dc8bb9b3cd9ca26e08baa6935421f619cd18e`, [code](run.js), [agrégats](metrics.json). 15 625 mots synthétiques de longueur 6, 562 500 vérifications de préfixe et échelle par flux (plus les comparaisons brute/extrema), 3 340 trajectoires distinctes de UNIT, 3 770 distinctes de LEVEL. 605 paires de durées décalées exactement sur historique. V8 20,656 s, une exécution, aucun accès réserve. CSV Bitstamp 2012–21, borné aux lignes préenregistrées.

| Lecture | 2015 | 2016 | 2017 | 2018 | 2019 | 2020–21 |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 % | 53,068 % | 46,597 % | 44,368 % | 51,005 % | 57,362 % |
| LENGTH | 46,254 % | 46,667 % | 53,575 % | 49,085 % | 50,311 % | 51,653 % |
| OPEN | 46,032 % | 53,013 % | 49,760 % | 53,197 % | 58,001 % | 50,633 % |
| TRANSITION | 55,393 % | 49,890 % | 50,637 % | 53,302 % | 51,938 % | 51,402 % |
| REVERSE | 53,997 % | 50,614 % | 55,156 % | 51,289 % | 55,327 % | 50,991 % |
| UNIT | 53,161 % | 48,782 % | 51,020 % | 53,429 % | 47,401 % | 52,091 % |
| LEVEL | 47,697 % | 52,024 % | 44,528 % | 50,402 % | 54,512 % | 49,670 % |
| FIX4 | 50,012 % | 49,460 % | 48,537 % | 53,080 % | 48,945 % | 50,660 % |
| CLOCK-LAG | 53,881 % | 46,923 % | 50,548 % | 50,108 % | 50,708 % | 49,162 % |
| TOKEN-LAG | 58,533 % | 48,004 % | 49,301 % | 52,269 % | 51,289 % | 50,789 % |

### Le contrôle de nouveauté et de transfert

2015 TRANSITION 55,393 % contre LAST 44,059 % (+41 directions, borne +6,675 pp) ; le retard du token est meilleur à 58,533 % et la borne contre UNIT −1,189 pp, contre CLOCK-LAG −2,455 pp. En 2018 la comparaison favorable au LAST inversé ne démontre pas plus que les témoins. 2019 OPEN (état observable, sans contenu riche) 58,001 %, +25 net contre LAST 51,005 %, borne +0,862 pp, mais 2020/21 OPEN 50,633 % contre LAST 57,362 %, −52 directions et borne −11,530 pp. Aucun transfert.

2020/21 TRANSITION 51,402 % contre LAST 57,362 %, −41 directions, borne −9,933 pp ; UNIT 52,091 %, LEVEL 49,670 %. Codes distincts du candidat sur 615/731 (REVERSE), 608/731 (UNIT), 468/731 (LEVEL), 702/731 (FIX4), 452/731 (CLOCK-LAG), 121/731 (TOKEN-LAG). 82 fermetures sur transition et 139 sur LEVEL (comptes de déclencheurs, pas tous les plafonds), donc le contraste LEVEL n'apparie pas le taux d'activation. Le calendrier décalé conserve les durées, mais ne valide pas l'ordre causal du contenu. État ouvert vide/fragile/robuste : 122/434/175. Ne pas assouplir les conditions après résultat.

60 évaluations causales, un lot. TWIN 56,317 % descriptif seulement ; pas de décision par origine, prix, poids, ordre ni réserve publiés. Pas de promotion.
