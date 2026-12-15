# VALID : le menu J+1 à six familles reste trop étroit pour un sélecteur imparfait

On reprend le **petit menu diversifié gelé**, pas le grand atlas. Les deux ensembles 2020/2021 reproduisent les tailles et scores TWIN du diagnostic précédent ; classes 211/155 et 187/178. Le nombre d'erreurs tolérables est borné par le coût le plus faible et le plus élevé observés entre classes, sans supposer la composition exacte des erreurs. Dans tous les cas de la table, la borne inférieure sur le nombre de réparations accessibles dépasse le budget optimiste, donc l'argument ne repose pas sur des erreurs impossibles au sein du menu.

| Pli | Menu | Plafond avec réponses | Même les erreurs les plus chères | Au plus si toutes peu coûteuses |
|---|---|---:|---:|---:|
| 2020 | Deux branches choisies pour leur diversité | 61,108 % | 3 | 4 |
| 2020 | Six familles | 61,431 % | 4 | 6 |
| 2021 | Deux branches choisies pour leur diversité | 61,167 % | 4 | 4 |
| 2021 | Six familles | 61,448 % | 5 | 5 |

En 2019, même l'oracle des six n'atteint pas le seuil : 59,647 %. En 2021, l'objectif ne laisse donc que cinq mauvaises bascules au mieux avec six familles, bien que l'oracle choisisse librement à chaque jour. En 2020, quatre erreurs sont sûres en poids, cinq ou six ne le sont pas. Ce diagnostic justifie d'élargir un menu par **erreurs réparables nouvelles** avant d'affiner un routeur, pas d'imposer un rythme à la sélection. Aucun de ces nombres n'est un score réalisable ni un contrôle du menu de plusieurs centaines d'experts. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu `node check.js <metrics-budget-diversity.json> <metrics-partial-quorum-bound.json>` après vérification de leurs empreintes sources.