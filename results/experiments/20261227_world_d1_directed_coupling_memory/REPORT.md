# Couplage dirigé à mémoire locale : pas de changement utile de décision

[Protocole avant fit](PROTOCOL.md) · [Code](runner.py) · [Métriques](metrics.json). 16 archives Bitstamp natives déjà qualifiées, hashes contrôlés dans le lecteur ; quatre actifs, 691 origines TRAIN et 731 MONITOR par cible. Aucune donnée Binance. Correction de la fenêtre de contrôle de volume avant fit (39 jours), pas de réajustement après les résultats. Deux runs identiques, SHA256 `b095ec844f9e588e0e7a216fa278947c0834ebd5c3f673019d8be985fc3d9892`. Causalité de préfixe et variance nulle vérifiées sur fixture ; prix archivés, pas de preuve de première réception. TWIN historique non apparié.

| Cible | LAST | EQUAL | STATIC | ROLL | STALE | UNWEIGHTED | FLIP-WEIGHTS |
|---|---:|---:|---:|---:|---:|---:|---:|
| BTC | 57,362 | 57,362 | 57,362 | 57,362 | 57,362 | 55,762 | 55,238 |
| ETH | 55,271 | 55,271 | 55,271 | 55,271 | 55,271 | 55,271 | 55,271 |
| XRP | 56,684 | 56,684 | 56,684 | 56,684 | 56,684 | 56,684 | 56,684 |
| LTC | 53,245 | 53,245 | 53,245 | 53,245 | 53,245 | 53,245 | 53,245 |

BA en %. **26/28 bras (dont les quatre LAST) prennent exactement les décisions du témoin à un signe**. Toutes les versions ROLL, STATIC, EQUAL et STALE reproduisent LAST sur chacune des quatre cibles. Ne pas traiter ces modèles comme de nouvelles sources de signal directionnel. Sur BTC, la version binaire des poids modifie 198 décisions (102 réparations/96 dommages) mais BA inférieure de 1,600 pp, borne −4,211 pp. Le témoin permuté modifie 207 décisions (105/102), BA inférieure de 2,124 pp, borne −4,584 pp. Les corrections brutes positives ne garantissent pas la BA positive : pondération des deux classes. Pour ROLL vs ces deux variantes, bornes −0,819 et −0,499 pp ; aucune supériorité robuste et zéro différence envers LAST. Les états et poids ont été calculés selon le protocole ; on n'a pas mesuré un gain de classement probabiliste. Une identité de décisions n'établit pas l'indépendance statistique des champs ou de toutes les autres méthodes de pondération possibles.

**Conclusion :** la localité des corrélations passées ne résout pas la sélectivité dans cette famille. Ne pas optimiser la fenêtre ou la coupure sur ces dates. Poursuivre les hypothèses apportant des corrections indépendantes ou une comparaison de classement, sans compter une variation de poids comme une amélioration.

Aucun modèle promu, aucun 60 % confirmé, réserve 2022–26 intacte. Rejouer `python runner.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21` après validation des fichiers SHA256. Aucune donnée brute ni trajectoire de prévision publiée.
