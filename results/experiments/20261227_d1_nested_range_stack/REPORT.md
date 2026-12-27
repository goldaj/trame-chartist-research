# Grammaire d'intervalles emboîtés : pas de transport, témoin sensible à sept observations

[Protocole avant fit](PROTOCOL.md) · [Code](runner.js) · [Métriques](metrics.json). Six fenêtres chronologiques, six bras (36 replays/ajustements). Les intervalles sont traités à leur clôture, la pile ne redécoupe pas les états passés. Fixture parent/frère/rupture/égalité/préfixe passée. Deux exécutions identiques, puis diagnostic post-hoc séparé ajouté et deux nouvelles exécutions exactement identiques ; tous les agrégats des 36 bras inchangés.

| Fenêtre | TRAIN | Test | LAST | ADJACENT | DEPTH | NESTED | ROLL | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 1080 | 365 | 44,059 | 44,059 | 44,208 | 45,207 | 47,931 | 51,751 |
| 2016 | 1445 | 366 | 53,068 | 48,855 | 50,769 | 46,099 | 45,522 | 49,661 |
| 2017 | 1811 | 365 | 46,597 | 45,045 | 45,552 | 45,384 | 46,619 | 49,271 |
| 2018 | 2176 | 365 | 44,368 | 49,073 | 45,660 | 45,786 | 53,786 | 49,028 |
| 2019 | 2541 | 365 | 51,005 | 51,651 | 51,403 | 51,871 | 50,793 | 49,576 |
| 2020–21 | 2906 | 731 | 57,362 | 54,831 | 55,560 | 54,105 | 50,458 | 50,621 |

BA en %. 2020/21 : profondeur 1/2/≥3 sur 438/249/44 origines, âge mère 0/1–3/≥4 sur 438/184/109. L'enveloppe mère et le rolling 8 indiquent des positions différentes sur 219/731 jours. NESTED change 253 décisions face à LAST, score 54,105 % (borne −7,182 pp), ROLL 50,458 %, DEPTH 55,560 %, LAG 50,621 % ; aucune amélioration de LAST 57,362 %. Les variantes ne sont pas simplement identiques, mais ni la pile ni l'âge ne donnent un gain transporté. En 2015 et 2018, certains témoins ROLL/LAG surpassent LAST, pas NESTED avec borne positive.

## Diagnostic post-hoc de la fragilité de LAST

Il existe une raison concrète de **ne pas interpréter le gain de ROLL en 2018 comme un progrès**. Dans l'étude [grammaire générative](../20261227_d1_class_conditional_markov_grammar/REPORT.md), le témoin LAST 2018 vaut 55,632 %. Ici, exactement les mêmes 365 cibles 2018, mais TRAIN commence au premier indice utilisable 15 au lieu de 8 (car le nouveau token requiert plus d'historique). Il ne manque que **7 observations TRAIN**, 2176 au lieu de 2183. Diagnostic agrégé, ajouté après le test sans modifier les règles : le modèle à deux états inverse **les deux orientations**. Les deux probabilités conditionnelles sont situées à moins de 0,08 point de la prévalence TRAIN dans les deux cas. En conséquence le témoin à deux états inverse toutes les décisions 2018 et passe à 44,368 %. Les valeurs sont complémentaires à 100 % à l'arrondi ; ce n'est pas un gain de l'information emboîtée. L'effet tient à une marge d'apprentissage quasi nulle sur le TRAIN, non à une erreur de ciblage. Le diagnostic n'est pas une nouvelle règle ; ne pas choisir l'amorce qui rend le résultat meilleur après coup.

**Implication :** même une comparaison appariée sur TEST peut produire un écart artificiellement grand si l'amorce TRAIN modifie la direction d'un témoin fragile. Pour les prochaines familles, fixer un support TRAIN commun jusque dans les premières observations, rapporter stabilité du signe de l'effet et comparer à une référence robuste préspécifiée, plutôt que déclarer vainqueur une variante 2018. Une marge proche de zéro est une incertitude sur le sens, pas une grammaire à exploiter. Aucune promotion ni changement de référence gelée, réserve intacte. TWIN historique non apparié. Aucun 60 % confirmé.
