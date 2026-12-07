# H1-433 · RRPVINTAGEBATCH : deux concordances le jour même, pas quatre

Les cinq CSV manquants de H1-430 ont été obtenus en lots de deux, et les trois précédents sont réutilisés sans changement. Les huit colonnes portent le millésime demandé et aucune ne contient de date d’observation ultérieure. [Documentation ALFRED sur les millésimes](https://alfred.stlouisfed.org/help/downloaddata).

| Opération 2021 | Millésime de la veille | Millésime du jour |
|---|---|---|
| 1er avril | Pas encore présent | Pas présent, dernière observation au 31 mars |
| 3 septembre | Pas encore présent | Montant strictement égal à NY Fed |
| 10 septembre | Pas encore présent | Montant strictement égal à NY Fed |
| 31 décembre | Pas encore présent | Pas présent, dernière observation au 30 décembre |

Le 3 et le 10 septembre complètent une preuve de présence au millésime du jour malgré le champ NY Fed remanié le 16 septembre. L’absence le 1er avril et le 31 décembre montre qu’une règle **disponible le jour même dans ALFRED** n’est pas universelle. Elle ne prouve pas l’absence du côté NY Fed ; elle n’identifie ni le premier millésime ultérieur ni l’heure de mise à disposition. Quatre événements choisis pour contrôler l’horloge ne qualifient pas une série exhaustive.

[Code](../../../research/token_grammar/rrpvintagebatch_h1.py), [protocole](PROTOCOL.md), [empreintes et statuts](metrics.json). Deux réexécutions identiques, aucun niveau ALFRED republié, aucun modèle ou cours lu.