# Écart d'ouverture H+1 : distinguer corps et discontinuité inter-bougie

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 16 archives Bitstamp natives SHA-256 vérifiées, 8756 TRAIN, deux fenêtres DEV de 1 460 heures. 20 évaluations et 1176 fixtures OHLC exactes, invariances d'échelle, translation et miroir. Pas d'ouverture future : seule la bougie déjà close est lue. L'écart O_t−C_{t−1} est distinct du spread bid-ask ou d'une preuve de liquidité.

| Bras | Août–septembre 2019 | Novembre–décembre 2019 |
|---|---:|---:|
| LAST | 54,783 % | 57,266 % |
| GAP | 54,783 % | 57,266 % |
| BODY | 54,859 % | 57,310 % |
| JOINT | 54,859 % | 57,310 % |
| DOMINANCE | 54,786 % | 56,733 % |
| REL-RANGE | 55,369 % | 57,299 % |
| RANGE-JOINT | 55,369 % | 57,299 % |
| LAG-GAP | 54,783 % | 57,266 % |
| LAG-JOINT | 54,783 % | 57,266 % |
| LAG-GAP-FRESH-BODY | 55,291 % | 57,537 % |

Écart nul sur 199/268 origines, signe négatif 541/570, positif 720/622. Gap et corps de sens opposé sur 693/611 ; gap domine le corps en magnitude sur 157/173. Classe relative gap/range : 199/1186/75/0 et 268/1082/110/0. Le canal contient donc de l'information distincte mais GAP reproduit exactement LAST dans les deux DEV. JOINT reproduit exactement BODY (28 puis 37 changements par rapport à LAST, +2/+1 bonnes réponses nettes, bornes négatives). REL-RANGE : +10/+1 bonnes réponses nettes, 46/53 changements, réparations/destructions par classe [28,0]/[0,18] puis [27,0]/[0,26] ; bornes −0,175/−0,576 pp. Le témoin LAG-GAP-FRESH-BODY atteint 55,291/57,537 %, +7/+4 net mais bornes −0,235/−0,344 pp. La comparaison au témoin simple ne démontre ni transport statistique ni attribution à l'association d'ouverture. Ne pas retenir un bras sur ces deux fenêtres déjà explorées.

Pas de promotion ni réserve 2022–2026. CUT descriptif non apparié. Aucun prix, poids ou vecteur de décision publié.
