# J+1 · décoder les événements qui imposent le signe

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/8b9be879224921841b9e506552e51d559bec906e/results/experiments/20261228_d1_next_emission_exclusive_decoder/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json).

72 évaluations causales (48 relectures +24 nouvelles), 12 oracles séparés (6 relectures +6 nouveaux). 54/54 parités exactes BA et NLL antérieures. 729 fixtures de marginalisation ; le contrôle a posteriori d'admissibilité de chaque vrai couple E,Y a passé sur toutes les origines. La preuve du masque provient de la partition exacte précédente, sur entiers cents ; aucun label futur à l'inférence causale. Si l'événement prédit impose un seul côté, on le prend ; sinon LAST, sans abstention.

| DEV | Jours | E vrais exclusifs | E prédits exclusifs (légal) | E prédits exclusifs justes | LAST BA % | Légal BA % | Oracle exclusif BA % (non causal) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 24 | 11 | 2 | 44,059 | 42,712 | 47,083 |
| 2016 | 366 | 35 | 18 | 3 | 53,068 | 52,894 | 57,692 |
| 2017 | 365 | 33 | 18 | 3 | 46,597 | 46,597 | 51,742 |
| 2018 | 365 | 37 | 11 | 3 | 44,368 | 44,379 | 48,785 |
| 2019 | 365 | 35 | 16 | 2 | 51,005 | 51,005 | 55,642 |
| 2020–21 | 731 | 79 | 34 | 10 | 57,362 | 57,236 | 61,250 |

**Pourquoi le gain de l'oracle ne devient pas un gain réel.** Sur 2020–21, 79/731 événements vrais imposent un côté (10,81 %). L'oracle logique ne fait aucune erreur sur ces 79 et corrige 29 erreurs LAST sans dégrader de bonne réponse : 61,250 % contre 57,362 %, borne de l'écart +2,782 points. C'est uniquement une capacité conditionnelle à la connaissance de l'événement futur, donc non prédictive. Il faut une meilleure détection des événements rares réellement informatifs.

Le candidat légal sélectionne 34 événements exclusifs, seulement 10 ont le bon type (29,41 % de précision et 12,66 % de rappel des 79), alors que son top1 global de type était 84,952 %. Parmi les 34 choix de côté, 23 sont corrects ; LAST en avait 24, donc −1 réponse sur les 731. Une seule décision se dégrade ; BA 57,236 %. Sur les six fenêtres, TOP1-EXCL, LEGAL-TOP1-EXCL et LAG-PG-EXCL donnent les mêmes résultats agrégés ; l'argmax légal diffère de l'argmax brut sur un seul cas en 2015 et aucun ensuite. Les mesures globales élevées reflètent surtout le type « aucune émission » et ne garantissent pas la détection des cas utiles à la direction. Le témoin périmé change davantage de décisions mais perd 20 réponses en 2020–21. Aucune promotion.

Les sorties nouvelles étant dures, aucune NLL artificielle n'est attribuée. Ne pas retuner les fenêtres connues. Comparer à l'avenir la détection sur événements exclusifs, et à des prévisions directes de signe à même budget et mêmes cas. Réserve 2022–26 fermée ; aucun prix, poids, prévision individuelle ni conseil de placement publié.
