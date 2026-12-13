# GRAM — Clore tôt un token de deux sources sans transformer le silence en zéro

Le motif d’accord est le produit de deux signes. Un zéro **reçu** suffit à certifier le motif neutre ; un zéro **supposé**, non. Sur 81 scénarios équipondérés artificiels :

| Règle, plafond deux minutes | Verdicts certifiés et justes | Verdicts faux | Délai moyen de toute émission |
|---|---:|---:|---:|
| Clôturer dès que toutes les complétions concordent | **48 (59,26 %)** | 0 | **1,148 min** |
| Attendre les deux sources | 36 (44,44 %) | 0 | 1,444 min |
| Remplacer les absences par zéro | 61 (75,31 %) justes, sans certificat | **20 (24,69 %)** | 1,444 min |

Les deux premières règles publient « ? » quand l’échéance est atteinte sans preuve. Sur **6 561** séquences de deux minutes, le deuxième token peut être émis plus tôt dans **1 368 cas (20,85 %)** même en imposant l’ordre d’origine ; il n’est jamais émis plus tard avec cette règle. L’ordre du texte retarde cependant le deuxième token par rapport à son propre calcul sur 693 séquences avec la logique, contre 405 en attendant toujours les deux sources : un calcul plus rapide révèle plus souvent le blocage amont. L’émission de « ? » est définitive pour cette version du texte.

[Protocole préalable](PROTOCOL.md) · [Code](check.py). Deux exécutions identiques ; aucun dépassement, aucune erreur des deux règles sûres, information monotone et accord lorsque tout arrive avant le plafond vérifiés. Ceci ne concerne qu’un champ de produit ; un token qui expose également les deux signes bruts ne peut pas les certifier de cette manière. Aucun marché, score BTC ou réserve lue.
