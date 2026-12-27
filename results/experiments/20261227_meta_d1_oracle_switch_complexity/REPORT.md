# Oracle J+1 : deux changements idéaux suffisent à 60 %, mais 233 pour atteindre le plafond

[Protocole avant calcul](PROTOCOL.md) · [Code](runner.js) · [Métriques](metrics.json). Six experts exactement reproduits du [lot grammaire générative](../20261227_d1_class_conditional_markov_grammar/REPORT.md), TRAIN 2913, 731 cibles MONITOR 2020/21. **Oracle rétrospectif, pas une prévision.** À chaque jour on peut choisir librement un expert en connaissant les réponses. BA maximale exacte sous chaque budget de changements d'identité ; la chaîne n'est pas publiée et aucun seuil d'action n'est estimé. Programmation dynamique entière, fixture exhaustive, vérification de l'union et monotonie, deux replays identiques. Les budgets ne sont pas des contraintes imposées à TRAME : ils servent à comprendre la difficulté d'un sélecteur. Aucun accès réserve.

## Les six experts appris (2020/21)

| Nombre maximum de changements | BA oracle |
|---:|---:|
| 0 | 57,362 % |
| 1 | 58,306 % |
| 2 | 60,104 % |
| 4 | 61,535 % |
| 8 | 64,302 % |
| 16 | 67,508 % |
| 32 | 71,929 % |
| 64 | 78,796 % |
| 128 | 87,250 % |
| 256 | 94,904 % |
| 730 | 94,904 % |

La référence simple sur ce lot est LAST 57,362 %. Avec connaissance des réponses, **deux changements seulement** suffisent à 60,104 %, 25 à 70 %, 72 à 80 %, 159 à 90 %. Le plafond des six experts est 94,904 % (233 changements minimum pour l'atteindre), donc ils ne peuvent atteindre 95 %, 99 % ni 100 %, même si l'algorithme changeait à chaque date. La priorité pour dépasser ce plafond d'oracle serait des expertises qui corrigent les erreurs communes ; ce n'est pas la même chose que découvrir un routeur causal.

| Période, six experts | BA max | Changements min 60% | 70% | 80% | 90% | Min au plafond |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2020 | 94,928 % | 1 | 11 | 33 | 79 | 116 |
| 2021 | 94,850 % | 3 | 15 | 41 | 82 | 117 |
| 2020–21 | 94,904 % | 2 | 25 | 72 | 159 | 233 |

Les supports annuels sont optimisés séparément avec leurs propres dénominateurs de BA, pas une décomposition additive exacte du budget poolé. Pour le seuil de60%, 2 changements dans l'optimisation poolée ne signifient pas que les deux années atteignent 60% séparément. 2020 meilleur seuil fixe 59,651% vs 55,642% en2021. Les changements qui semblent suffisants à 60% ont été choisis **en voyant les réponses** et ne sont ni nécessairement basés sur une situation observable ni stables.

## Témoin dégénéré : LAST et son inverse

| Période | Min changements 60 % | 90 % | 95 % | 99 % | 100 % |
|---|---:|---:|---:|---:|---:|
| 2020 | 1 | 87 | 125 | 159 | 167 |
| 2021 | 3 | 111 | 149 | 179 | 185 |
| 2020–21 | 3 | 196 | 274 | 338 | 352 |

Cette paire couvre toutes les réponses par construction et atteint 100 % sur 731 jours avec 352 changements minimum (un changement toutes les ~2,08 origines en moyenne). Ce n'est **aucune découverte prédictive**, même si l'oracle rend la cible parfaite. Le vrai problème est donc de préqualifier les erreurs communes des experts et de prouver qu'un signal disponible détecte les changements pertinents. Le seuil 60 % rétrospectif paraît proche en budget de changements, mais la génération des changements est une tâche entièrement différente, non résolue.

Diagnostic mathématique uniquement, six frontières, aucun nouveau backtest causal ni bras marché ajouté. La réserve reste intacte, aucun 60% confirmé.
