# VALID — Les battements du BTC forment un alphabet exploitable sans inventer de données
Contrôle sans labels de **43 824 origines UTC** (2017–21). Un battement est une variation horaire assez grande par rapport à la médiane des 24 précédentes. Six délais nécessitent sept battements clos, sans franchir de trou.

| Seuil de battement | Couverture 48 h | Couverture 72 h | Couverture 120 h |
|---|---:|---:|---:|
| 1,5 × médiane | 43 708 | 43 824 | 43 824 |
| 2 × médiane | 38 560 | 43 512 | 43 824 |
| 3 × médiane | 13 122 | 28 264 | 41 736 |

À **1,5 × et 72 h**, les 27 états sont déjà présents en 2017 ; aucune origine ultérieure sans code d'entraînement. Le plus fréquent pèse 24,08 %, ce n'est pas un alphabet uniforme. À **3 × et 72 h**, la couverture tombe à 64,49 % et 139 origines ultérieures tombent dans un code non vu en 2017. Le premier convient mieux comme test de faisabilité opérationnelle, pas comme choix prédictif.

Prochain essai : comparer ce résumé de rythme à un témoin déphasé et à une référence délai moyen sur **la même cible H+1 fixe**, sans relâcher la règle d'horloge ni choisir le meilleur des neuf après lecture des scores. Aucun label, score ou observation de réserve utilisé.

[Protocole avant calcul](PROTOCOL.md) · [Dénominateur](ERRATUM.md) · [Code](check.py) · [Comptes détaillés](results.json).
