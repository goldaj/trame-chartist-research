# TRAME : témoin décalé à H+1 pour 122 changements oracle

**Diagnostic à réponses connues, pas de signal causal.** Sur 17 520 heures BTC 2020/21, l'oracle à 122 changements parmi huit experts atteint 60,02 % avec les vrais résultats (CUT 55,31 %, +4,71 points). Appliquer la même optimisation à 51 rotations synchronisées des réponses, par semaines et séparément au sein de chaque année, donne :

| Mesure | Médiane des témoins | 95e centile | Maximum |
|---|---:|---:|---:|
| Score absolu de l'oracle | 55,60 % | 56,09 % | 56,34 % |
| Gain sur CUT lui-même décalé | +5,65 pts | +5,96 pts | +6,23 pts |

**Aucun témoin n'atteint 60 % en niveau**, mais les 51 dépassent le gain réel mesuré sur leur repère CUT déplacé. Le niveau de l'oracle réel exploite l'alignement des réponses avec les prédictions historiques ; le gain relatif des oracles déplacés montre surtout l'avantage du choix a posteriori sur un repère dégradé. Ce ne sont pas deux mesures interchangeables. Les rotations sont dépendantes, une coupure de 24 heures apparaît dans le lot horaire (pas de désalignement de l'heure UTC), et ce petit témoin synchronisé ne couvre pas toutes les permutations. Aucune p-valeur et aucune preuve hors échantillon.

Le [témoin J+1](../20261218_d1_oracle_switch_placebo/REPORT.md) a autorisé cinq commutations et 2 601 couples croisés, donc ne pas comparer naïvement les proportions de dépassement entre horizons. La réserve 2022–2026 reste fermée. [Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json).
