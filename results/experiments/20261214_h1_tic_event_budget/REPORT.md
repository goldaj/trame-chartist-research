# H1 — trois publications TIC ne couvrent pas assez d'erreurs

Avec les [horloges contemporaines qualifiées](../20261214_world_tic_cross_currency_clock/REPORT.md), la référence CUT reste **55,714 %** sur 43 800 origines. Même si toute erreur était réparée sans dommage sur les heures qui suivent les communiqués :

| Masque autorisé | Origines | Erreurs accessibles | Plafond global idéal |
|---|---:|---:|---:|
| Premières 24 h par publication | 72 | 29 | 55,780 % |
| Premiers sept jours | 504 | 211 | 56,196 % |
| État maintenu jusqu'à la suivante, puis sept jours | 1 612 | 681 | 57,266 % |

À 24 h, le faux calendrier avancé de sept jours couvre aussi **29 erreurs**. Sur sept jours il en couvre **232** contre 211 ; le décalage inverse ne couvre que 480 heures car il traverse un trou de 24 h du corpus (204 erreurs, comparaison non appariée). Même l'oracle étendu au maintien de l'état est proche des deux calendriers déplacés. Ce contrôle concerne le budget de couverture, pas l'identification d'un effet macro.

Les 1 612 origines de l'état prolongé ne constituent toujours que **trois publications** d'un même épisode. Pour tester la macro comme source nouvelle, d'abord étendre le registre de millésimes hors crise et distinguer innovation, révision et disponibilité. Pas de nouveau fit ni d'imputation dans le trou.

Reproduction : `python h1_tic_event_budget.py` depuis la racine des sorties gelées. Aucun score prédictif, prix individuel, ni accès à la réserve.
