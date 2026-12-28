# Étendue relative par unité de volume — J+1
Protocole e85c7f0bf1274a6aaa4b0f755e9a66120b8c737e. 4096 fixtures, 48 ajustements, mêmes dates et classes pour tous les bras, 11 ratios inconnus en 2015 (aucune abstention), zéro ensuite. Rapport étendue relative/volume natif, pas un spread ou impact de marché mesuré.
 
| DEV | LAST | RANGE | VOLUME | PAIR | RATIO | JOINT | ROT | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 % | 48.093 % | 46.730 % | 47.827 % | 47.204 % | 47.579 % | 50.490 % | 49.007 % |
| 2016 | 53.068 % | 46.896 % | 49.048 % | 46.868 % | 55.504 % | 47.711 % | 46.392 % | 52.134 % |
| 2017 | 46.597 % | 48.736 % | 48.382 % | 49.086 % | 53.617 % | 50.973 % | 46.609 % | 50.607 % |
| 2018 | 55.632 % | 56.591 % | 50.883 % | 51.242 % | 56.211 % | 55.621 % | 47.040 % | 54.483 % |
| 2019 | 51.005 % | 52.451 % | 51.109 % | 51.010 % | 51.737 % | 51.654 % | 51.005 % | 47.599 % |
| 2020 | 57.362 % | 50.173 % | 54.980 % | 50.936 % | 48.050 % | 53.213 % | 54.007 % | 52.137 % |

**Conclusion.** RATIO 53,617 % en 2017 vs LAST 46,597 %, +30 prévisions nettes, borne +0,872 pp, mais 48,050 % en 2020/21 vs 57,362 %, 63 prévisions nettes perdues, borne −13,221 pp. JOINT 53,213 % récent, −26 nettes, inférieur à VOLUME seul 54,980 %. ROT des volumes change 281/731 symboles RATIO, LAG 308 ; les deux battent le rapport frais en dernier lot. En 2018 RATIO 56,211 % ne dépasse pas RANGE56,591 et borne négative ; aucun transport ni sens causal établi. La variable n'est pas réductible au simple croisement des tests médians, mais aucun gain directionnel robuste. Pas de 60 % confirmé ni retuning.

Agrégats par classe et NLL dans metrics.json. Reproduire `node run.js <préfixe CSV lignes 1–3654>` ; SHA source et FNV épinglés. Recherche historique personnelle non commerciale, aucune donnée brute, décision individuelle, ni poids publiés. TWIN gelé non apparié, réserve fermée.
