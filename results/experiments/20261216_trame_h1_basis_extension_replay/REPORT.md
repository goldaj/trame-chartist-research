# Coinbase–Bitstamp : le gain initial disparaît sur les nouvelles heures

> **Follow-up audit (16 December):** 61.721% is the ceiling from arbitrarily reversing all CUT errors on covered hours. The [exact oracle over the actual frozen candidate votes](../20261216_trame_h1_basis_menu_union/REPORT.md) is only **55.364%**, from 10 distinct repairs (CUT: 55.308%). These answer different questions; neither is an attainable out-of-sample score.

Les **1 304 nouvelles heures** ont toutes passé l'appariement exact, 652 en 2020 et 652 en 2021. Aucun réglage : les empreintes des modèles sont identiques et toutes les prévisions des 1 272 anciennes heures restent identiques.

| Nouvelles heures seulement | Précision équilibrée | Corrections / erreurs ajoutées |
|---|---:|---:|
| CUT | **57,448 %** | 0 / 0 |
| Bitstamp seul | 57,062 % | 2 / 7 |
| Écart Coinbase récent | **57,139 %** | 1 / 5 |
| Même signal, retardé de 2 h | 57,214 % | 4 / 7 |

La variante récente reste sous CUT dans les deux années. Sur les **17 520 heures** avec CUT en secours, elle passe de 55,313 % (ancien périmètre) à **55,290 %**, sous CUT 55,308 %. Aucun candidat retenu.

L'extension fait monter le plafond théorique de **58,554 % à 61,721 %** : avec les réponses, davantage d'erreurs sont corrigibles dans les heures couvertes. Sans les réponses, la règle gelée fait moins bien. On ne manque donc plus *seulement* de couverture sur ce lot : il manque un critère capable de choisir les corrections.

[Protocole avant calcul](PROTOCOL.md), [code](run.py), [métriques](metrics.json), deux sorties identiques (SHA-256 c10e692a6fd9892e6a90f1783b3a6dbb888cd55c9b3c584fb886ba7180ede3dc). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <BASIS-TURN-H1/run.py> <inventaire/metrics.json> <cache-Coinbase-privé> <panel-privé>`. Réserve 2022–26 fermée et aucune série de prix publiée.
