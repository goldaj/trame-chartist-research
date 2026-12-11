# D1-1241 · Une troisième source doit corriger davantage que quatre jours

Les deux premiers lots n’ont **pas** démontré 97 corrections : c’était leur plafond calculé a posteriori. Voici le minimum de nouvelles erreurs à corriger sur les 1 826 jours, sous l’hypothèse favorable qu’un sélecteur récupère d’abord les anciennes erreurs qui pèsent le plus. Les fourchettes couvrent les deux attributions de classes compatibles.

| Corrections déjà récupérées parmi 97 | Nouvelles, classe rare | Nouvelles, classe fréquente |
|---:|---:|---:|
| 0 % | 93 | 108 |
| 25 % | 69 | 80 |
| 50 % | 46–47 | 54–55 |
| 75 % | 26–27 | 30–31 |
| 100 % | 4–5 | 5–6 |

Ces minima supposent **aucune erreur nouvelle**. À 50 % du potentiel ancien, dix faux changements dans la classe rare portent les minima à **56–57** (rare) ou **65–67** (fréquente). Un indicateur très rare ne peut donc pas promettre seul une sortie du plateau. Les bornes d'opportunité servent à écarter un candidat trop peu présent, pas à l'entraîner, ni à interpréter le taux comme de la validation. Le recouvrement des corrections doit être mesuré séparément.

Arithmétique exacte en entiers, deux calculs identiques, tests de monotonie et retour au plafond publié, aucun fit ni label individuel. `node research/token_grammar/d1_third_source_budget_1241.mjs results/experiments/20261211_s3r_d1_disjoint_sources_upper_envelope/metrics.json`. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/d1_third_source_budget_1241.mjs) · [Métriques](metrics.json).
