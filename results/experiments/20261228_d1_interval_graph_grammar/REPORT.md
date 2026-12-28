# Graphe d'intersection des bougies — transfert J+1

Protocole 346a96daa393a1d8322a36c221eb9dbf5dc34b56, 1296 fixtures (clique et invariances exactes), 42 ajustements, mêmes dates et classes pour tous les bras. 
| DEV | LAST | DEGREE | CLIQUE | RUN | JOINT | ROT | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 47,401 % | 50,144 % | 44,059 % | 47,401 % | 49,560 % | 52,602 % |
| 2016 | 53,068 % | 48,123 % | 49,908 % | 53,068 % | 48,123 % | 46,319 % | 48,846 % |
| 2017 | 46,597 % | 51,034 % | 50,037 % | 46,597 % | 51,034 % | 53,694 % | 48,518 % |
| 2018 | 55,632 % | 49,881 % | 49,751 % | 55,632 % | 49,881 % | 47,378 % | 49,844 % |
| 2019 | 51,005 % | 50,905 % | 53,397 % | 51,005 % | 50,905 % | 52,998 % | 50,622 % |
| 2020 | 57,362 % | 52,346 % | 53,409 % | 57,362 % | 52,346 % | 54,818 % | 47,774 % |

**Diagnostic.** RUN n'occupe que deux états TRAIN dans les six fenêtres, et ses décisions reproduisent LAST partout. JOINT n'occupe que 14 états TRAIN comme DEGREE et donne exactement les mêmes scores dans les six fenêtres ; l'ordre de la chaîne n'apporte donc pas de gain dans cette version. ROT change 439/731 états JOINT dans le dernier lot (le degré et la clique sont pourtant invariants à cette rotation historique), LAG 507/731. Aucun gain transporté. Les améliorations CLIQUE 2015 (50,144 vs LAST 44,059, borne +1,973 pp) et DEGREE 2017 (51,034 vs 46,597, borne +0,542 pp) restent sous le témoin LAG/ROT respectivement et ne passent pas 2018/2020–21. Sur 731 jours récents JOINT 52,346 vs LAST 57,362, borne −8,995 pp, 37 prévisions nettes perdues. La clique 53,409 % perd 34 prévisions nettes. Aucun 60 % confirmé, ni transfert depuis H+1. Aucun retuning. Les enveloppes ne certifient pas un trajet, ni un niveau réellement échangé.

Voir metrics.json pour support et détails des changements par classe. Reproduire `node run.js <préfixe CSV lignes 1–3654>` ; SHA source dans protocole, FNV dans runner. Recherche historique personnelle non commerciale, aucune donnée brute, décision individuelle, ni poids publiés. TWIN gelé non apparié, réserve fermée.
