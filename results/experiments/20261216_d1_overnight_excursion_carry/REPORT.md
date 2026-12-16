# J+1 — Le retour vers un ancrage après minuit ne passe pas TWIN

| Précision directionnelle équilibrée | 2020, 366 j | 2021, 365 j |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Déplacement seul | 57,765 % | 51,751 % |
| Excursion traversant minuit | 55,592 % | 55,417 % |
| Déphasage de la deuxième journée | 55,829 % | 54,868 % |

152 puis 141 excursions qualifiées, mais rotation ne change le statut que pour 8 puis 11 jours : elle modifie l'ordre des incréments sans changer le déplacement final, et ne distingue que les retours intermédiaires. Le Brier de 2021 reste moins bon que TWIN et le témoin. Les intervalles de différence d’exactitude équilibrée vs TWIN traversent zéro. Pas de modification de règle après mesure.

Précontrôle UTC sur trois dates réussi. `PYTHONPATH=. python check.py parent.py loader.py`, parent `df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b`, loader `10c6180e85ec6d893f128f902da9568d4825835b`. Une fixture synthétique a d’abord échoué car la première séquence faisait revenir les deux chemins ; remplacée par une vraie distinction avant la lecture des données par le parent. Le seuil est connu à la séparation des deux journées, le statut de retour seulement après la seconde clôture. Aucune réserve ni données individuelles.
