# D1 · Le résidu de volatilité des Treasuries ne bat pas TWIN

Protocole préalable 19dfc5038c7a12e7d0a288ced122f682bbf04a8f. Source Cboe legacy VXTLT, distincte de VIXTLT et du taux réel. 741 jours TRAIN avant 2020, 730 MONITOR 2020–21 dont 501 à point frais, mêmes masques et 229 replis exacts. Trois fixtures minuit passent ; contrôle des transitions d’une séance jointe et retard supplémentaire d'une séance. Ces horaires sont des conventions, pas des timestamps de millésimes.

| BA avec repli | Premier minuit local | Une séance plus tard |
|---|---:|---:|
| TWIN gelé | 56,403 % | 56,403 % |
| Âge seul ajouté | 54,600 % | 54,600 % |
| + VIX | 54,047 % | 54,374 % |
| + résidu VXTLT | 53,521 % | 54,374 % |

Bras complet : 50 réparations/64 erreurs nouvelles au premier horaire et 33/41 après retard. Le delta par blocs vs TWIN est négatif sur les deux percentiles 5–95 (−5,163 à −0,652 pp, puis −4,101 à −0,041 pp). Le delta contre VIX seul contient zéro au premier horaire (−2,443 à +1,410 pp) et ne se distingue pas au retard. Brier retardé 0,246123 contre 0,246454 pour TWIN, insuffisant pour une amélioration directionnelle. L’âge seul dégrade déjà malgré l’absence d’intercept, car un masque d'activation n’a rien d'une preuve de pertinence. Ce test n’invalide pas une interaction avec le niveau des taux réels, qui n’est pas évaluée ici. Pas d’accès à la réserve ni de score publié par origine.
