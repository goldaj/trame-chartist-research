# GRAM : les coupes restent mieux réparties, pas mieux informées

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu : préparer l'historique H1 épinglé, puis avec `PYTHONPATH=$PWD` et un seul fil CPU, exécuter `python research/trame_parallel/valid_midnight_marker.py && python check.py` depuis la racine disposant de `input/`. Précontrôle UTC et invariance au suffixe après émission réussis.

Seuils calés une fois sur 1 096 jours 2014–16, avec 274 coupes à chacun des quatre âges. Test sans cible sur 1 826 origines 2017–21 ; mêmes fenêtres finissant à 23 h UTC pour tous les bras, et contrôle sur des scores vieux de sept jours. La distance à la loi uniforme vaut la moitié de la somme des écarts absolus entre parts. Valeurs en %.

| Année | Coupes h6/h7/h8/h9 | Distance : par âge | Distance : seuil fixe | Désaccord avec le témoin à 7 j |
|---|---|---:|---:|---:|
| 2017 | 106/87/92/80 | 4,25 | 16,30 | 75,34 |
| 2018 | 97/95/91/82 | 2,60 | 14,66 | 76,71 |
| 2019 | 94/106/94/71 | 5,55 | 12,47 | 75,07 |
| 2020 | 85/84/96/101 | 3,83 | 24,73 | 74,86 |
| 2021 | 76/81/107/101 | 6,99 | 26,51 | 72,60 |

L'équilibre se transfère mieux que le seuil fixe sur les cinq années, malgré une dérive visible (h6 passe de 29,0 % à 20,8 %). Mais **le désaccord avec l'historique retardé est proche des 75 % déjà attendus sous un témoin indépendant tiré de TRAIN**, et le témoin retardé présente lui aussi une répartition proche. Séparer « le budget de coupe se transfère » et « l'emplacement aide la prévision ». Si les deux horizons essaient cette famille, comparer les probabilités à budget identique, coupes retardées et durées échantillonnées de TRAIN, sans promouvoir le simple gain d'équilibre. Aucun résultat BTC calculé, réserve intacte.
