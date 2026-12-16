# VALID — GLD : le gain d’amplitude tient surtout aux périodes antérieures à 2020
Sur les clôtures natives du titre GLD, modèle alimenté après une séance de garde. Les résultats concernent le quartile de l'amplitude de la **prochaine séance**, pas la hausse ou la baisse.

| Historique / test | Séances | Exact ratio → concentration | Brier ratio → concentration |
|---|---:|---:|---:|
| Long, 2015–18 | 1 005 | 26,07 → 27,86 % | 0,201113 → 0,200063 |
| Long, 2019–21 en continu | 756 | 28,17 → 27,78 % | 0,203076 → 0,202492 |
| Long, 2019 isolé | 251 | 24,30 → 26,69 % | 0,201767 → 0,197687 |
| Long, 2020–21 réinitialisé | 504 | 30,16 → 27,98 % | 0,203514 → 0,204739 |
| Récent, 2019 isolé | 251 | 25,10 → 25,10 % | 0,209334 → 0,205955 |
| Récent, 2020–21 réinitialisé | 504 | 30,95 → 29,37 % | 0,211168 → 0,211607 |

Les sous-lots séparés repartent de TRAIN et écartent la cible franchissant la frontière de 2019 : leurs scores ne se recombinent pas pour former le lot continu. TRAIN long 2 496 origines, TRAIN récent 501 ; longueur et période ne sont pas séparables. Les deux historiques montrent toutefois le même changement de signe du gain Brier entre 2019 et 2020–21, à l'inverse du constat S&P 500. Pas de transfert uniforme aux actifs ni de raison de déclarer que le plus long historique gagne universellement. Aucun prix brut, score de direction ou réserve ouverte.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Toutes les métriques](results.json).
