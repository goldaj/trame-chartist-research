# H+1 : choisir la source de prix par son propre volume classé

8338 heures WARM, 8413/8759 heures MONITOR communes avec repli CUT. Le volume est comparé via des rangs séparés par paire, sans unité commune supposée. Les modèles croisé et natif diffèrent réellement sur **45** verdicts. Le natif est sélectionné 1628 fois avec le volume courant, 1634 fois avec le retard, 4137 fois au rang local ; une sélection ne change pas toujours le verdict.

| Bras | Précision équilibrée | Corrigées / ajoutées | Brier | Borne à 5 % du gain (points) |
|---|---:|---:|---:|---:|
| CUT | 53.813 % | 0 / 0 | 0.24822 | 0.00 |
| implied | 53.501 % | 193 / 221 | 0.24788 | -0.67 |
| native | 53.556 % | 188 / 211 | 0.24788 | -0.68 |
| equal | 53.489 % | 187 / 216 | 0.24788 | -0.72 |
| fresh | 53.501 % | 191 / 219 | 0.24789 | -0.66 |
| reverse | 53.556 % | 190 / 213 | 0.24787 | -0.69 |
| lag | 53.501 % | 191 / 219 | 0.24788 | -0.66 |
| local | 53.477 % | 189 / 219 | 0.24788 | -0.73 |

Le modèle peut basculer à chaque heure. Les seuils de sélection sont les médianes WARM, non retouchées pour imposer un taux d'activation donné en 2021. Aucun résultat de trading ni accès à la réserve. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json).
