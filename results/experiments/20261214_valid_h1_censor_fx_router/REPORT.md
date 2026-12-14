# VALID · EUR/USD ne précise pas quand le menu CENSOR doit corriger BTC

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

1 032 désaccords admissibles d’ajustement au S1 2020 ; 4 415 origines test au S2, dont 2 834 sur support FX courant et retardé commun et 1 094 désaccords réellement admissibles. Même garde temporelle et mêmes dates pour les bras. Sur la grille entière, repli CUT hors des désaccords admissibles ; la source Forex reste un attribut, pas la cible.

| Bras | BA grille entière | BA support commun | AUROC du routeur | Corrigées / ajoutées |
|---|---:|---:|---:|---:|
| CUT | 57,451 % | 56,935 % | — | 0 / 0 |
| Contexte seul | 57,617 % | 57,210 % | 0,534 | 67 / 54 |
| Ajout EUR/USD signé | 57,461 % | 56,964 % | 0,529 | 51 / 46 |
| Ajout EUR/USD signé et amplitude | 57,309 % | 56,724 % | 0,536 | 34 / 37 |
| Les deux mesures FX retardées de sept jours | 57,456 % | 56,951 % | 0,531 | 32 / 29 |
| Oracle rétrospectif avec les réponses | 68,499 % | 74,143 % | non applicable | 488 / 0 |

Les variables FX changent **44 à 100** décisions par rapport au routeur interne, mais chacune lui fait perdre en précision directionnelle. Celle avec amplitude fait légèrement mieux en AUROC sans mieux décider au seuil prescrit. Les bornes mensuelles des variantes causales par rapport à CUT sont toutes négatives. Le petit avantage ponctuel du contexte seul n’atteint pas le seuil d’objectif et sa borne inclut zéro ; le témoin court d’un semestre ne permet pas de trancher sur d’autres régimes.

Rejeu en passant les archives privées de référence CUT et CENSOR puis le ZIP EUR/USD public déjà épinglé. Aucune valeur élémentaire, prix, prévision par cas ni accès à la réserve.
