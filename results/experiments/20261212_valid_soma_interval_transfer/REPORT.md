# Le masque des taux inconnus change cinq lectures de rationnement

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu des dix fichiers officiels épinglés par les [audits H1](../20261212_h1_soma_historical_transfer/REPORT.md), aucune bougie. `python check.py <dix fichiers JSON>` vérifie les empreintes et le filtre d'horloge.

| Zone autour du maximum publié | Oui certain | Non certain | Indéterminé | Aucun rationnement |
|---|---:|---:|---:|---:|
| 0 point de base | 7 | 26 | 5 | 9 |
| 0,1 point de base | 8 | 25 | 5 | 9 |
| 0,5 point de base | 10 | 23 | 5 | 9 |

Sur 38 refus, huit ont du nominal sans taux observable. Cinq verdicts restent indéterminés dans chacun des trois bras et le témoin qui impute ce nominal à zéro les classerait tous en non. Aux deux tolérances, un et trois cas respectivement changent de verdict face au maximum exact. Les bornes supposent l'ancre fixée aux taux publiés et ne récupèrent pas un hypothétique taux réel non publié. Conserver l'état indéterminé et la sensibilité de zone comme témoins distincts. Aucune performance prédictive évaluée, réserve fermée.
