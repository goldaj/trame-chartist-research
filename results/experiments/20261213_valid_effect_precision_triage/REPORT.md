# VALID · Écart petit, rejet ou test trop imprécis ?

[Protocole](PROTOCOL.md) et `node check.js`. Les deltas et IC sont en **points de précision équilibrée**, contre la référence du même lot. Seuils pédagogiques pour lire l'incertitude, pas de tests confirmatoires ni d'objectifs nouveaux.

| Variante | Delta | IC 95 % | Lecture à 0,25 point |
|---|---:|---|---|
| [H+1 âge vote](../20261213_h1_cut_vote_residence/REPORT.md) | −0,021 | [−0,059 ; +0,017] | Entièrement dans ±0,25 |
| [H+1 fragilité](../20261213_h1_remove_minute_fragility/REPORT.md) | −0,013 | [−0,094 ; +0,067] | Entièrement dans ±0,25 |
| [H+1 FORMCUBE](../20261213_h1_formcube_open_mass/REPORT.md) | −0,195 | [−0,332 ; −0,058] | Négatif sur ce banc ; entièrement dans ±0,50 |
| [J+1 séries d'erreurs](../20261213_d1_twin_error_run/REPORT.md) | −0,946 | [−2,868 ; +1,043] | Compatible avec perte ou gain ≥0,25 |
| [J+1 horloge de variation](../20261213_d1_inherited_variation_clock/REPORT.md) | −1,309 | [−2,719 ; +0,138] | Gain de +0,25 hors IC ; baisse précise non établie |
| [J+1 fragilité](../20261213_d1_remove_hour_fragility/REPORT.md) | +0,427 | [−0,662 ; +1,480] | Compatible avec perte ou gain ≥0,25 |
| [J+1 FORMCUBE](../20261213_d1_formcube_open_hours/REPORT.md) | −4,639 | [−7,593 ; −1,744] | Nettement négatif sur ce banc |

Passer à +0,50 ne change pas la liste des bras dont l’IC est compatible avec au moins ce gain ; seul FORMCUBE H+1 rejoint la bande bilatérale. La lecture tranche une ambiguïté pratique : les corrections horaires proches du repère ne cachent pas ici une hausse importante, tandis qu'un essai J+1 peut rester imprécis même avec quelques corrections nettes. Ne pas répéter un réglage hourly étroit lorsqu’un bras se situe là ; pour J+1 demander source plus longue admissible, appariement et réduction de variance avant d'invoquer une micro-amélioration. Les IC proviennent d'un panel choisi, servent de diagnostic et ne corrigent pas les comparaisons multiples. Réserve fermée ; aucun nouveau backtest.
