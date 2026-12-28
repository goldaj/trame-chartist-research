# Mot de position de clôture — transfert J+1
Protocole 1d8f90c6c5e51ee8c9822a6ed9b1248c8f1ec340. 6480 fixtures, 48 ajustements, mêmes dates et classes pour tous les bras. 
| DEV | LAST | RANK | COUNT | SIDE | RUN | JOINT | ROT | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 54,246 % | 45,954 % | 47,737 % | 44,990 % | 45,372 % | 46,203 % | 55,160 % |
| 2016 | 53,068 % | 47,903 % | 45,623 % | 47,125 % | 51,694 % | 46,749 % | 47,463 % | 53,516 % |
| 2017 | 46,597 % | 48,951 % | 51,208 % | 47,732 % | 50,330 % | 51,638 % | 52,313 % | 53,710 % |
| 2018 | 55,632 % | 54,556 % | 52,437 % | 51,826 % | 54,705 % | 52,996 % | 51,030 % | 48,216 % |
| 2019 | 51,005 % | 57,937 % | 51,357 % | 52,016 % | 56,339 % | 51,889 % | 51,639 % | 57,288 % |
| 2020 | 57,362 % | 54,126 % | 53,516 % | 54,770 % | 52,818 % | 53,718 % | 53,390 % | 50,048 % |

**Conclusion.** Pas de transfert du léger gain H+1. Sur 731 jours récents, COUNT 53,516 % vs LAST 57,362 %, 337 changements, −23 prévisions nettes, borne delta −8,150 pp. JOINT 53,718 % et −21 nettes, borne −7,541. Le témoin RANK seul 54,126 % fait mieux que JOINT ; en 2019 son 57,937 % (borne +1,567 pp vs LAST) est cohérent avec l'ancien résultat horizon spectrum car le rang est le même champ. Pas une percée indépendante. LAG gagne localement 2015, 2017, 2019 mais chute à 50,048 % en 2020/21. ROT change seulement 39/731 symboles JOINT, LAG 623/731. Les enveloppes ajoutent des états distincts (COUNT 74, JOINT 101 en dernier TRAIN) mais aucune preuve de gain. Aucun 60 % confirmé, pas de retuning.

Agrégats par classe et NLL dans metrics.json. Reproduire `node run.js <préfixe CSV lignes 1–3654>` ; SHA source dans protocole, FNV dans runner. Recherche historique personnelle non commerciale, aucune donnée brute, décision individuelle, ni poids publiés. TWIN gelé non apparié, réserve fermée.
