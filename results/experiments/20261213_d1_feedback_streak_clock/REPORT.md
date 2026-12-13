# J+1 — deux erreurs connues ne justifient pas de retourner TWIN

[Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats appariés par mois](metrics.json)

Cohorte commune **1 823 dates** : les deux erreurs ou réussites examinées sont celles de cibles terminées strictement avant l’origine. L’inversion est déterministe, sans apprentissage et sans usage de l’étiquette à l’instant de prévision.

| Déclencheur | Dates / erreurs de TWIN parmi ces dates | BA en inversant | Corrections / dégradations |
|---|---:|---:|---:|
| Ne rien changer | 1 823 / 45,80 % | 54,496 % | — |
| Deux erreurs passées | 365 / 45,48 % | 52,580 % | 166 / 199 |
| Deux erreurs, décisions du même sens qu'aujourd'hui | 113 / 45,13 % | 53,744 % | 51 / 62 |
| Deux réussites passées (contrôle) | 519 / 48,36 % | 53,347 % | 251 / 268 |

La règle à deux erreurs cède **1,916 point** (IC95 % par mois [−4,103 ; +0,376]). Son plafond en connaissant les réponses dépasse 60 %, mais l'erreur ne se concentre pas particulièrement aux dates déclenchées. La version même-sens a un plafond rétrospectif de **57,214 %** sur ce lot. Résultats non ajustés pour comparaisons multiples, aucun avantage ni raison de retuner sur ces dates. Référence complète inchangée à **54,521 %**, garde UTC réussie, deux replays exacts. Réserve fermée.