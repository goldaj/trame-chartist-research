# D1 · Le premier passage adaptatif ne se transfère pas au jour

Protocole préalable b6fce2af520ffcb4971dbdfc2e07b82597a9313a. Trois fixtures UTC de minuit vérifiées. 1 091 jours de TRAIN et 730 MONITOR tous appariés. La première traversée de 353 jours réels est comparée aux 357 du chemin inversé ; 394 rangs diffèrent, et 116 décisions diffèrent entre leurs modèles. Cinq historiques M1 épinglés ; deux blocs de 24 heures complets, marge d'une heure avant l'origine.

| Bras | Précision équilibrée | Corrections / nouvelles erreurs |
|---|---:|---:|
| TWIN | 56,403 % | — |
| Bilan seul | 56,127 % | 0 / 2 |
| Bilan et extrêmes | 55,345 % | 18 / 30 |
| Plus premier rang et signe ordonnés | 55,023 % | 60 / 69 |
| Premier rang et signe inversés | 55,898 % | 36 / 43 |
| Témoin rotation de 12 h | 52,383 % | 37 / 69 |

Le modèle d'ordre réel ne bat pas le témoin inversé (−0,876 point, quantiles par mois [−3,394 ; +1,653]) ni TWIN. Il améliore le Brier seul, moins que le témoin inversé. Le changement de cadence et la qualité du résumé ne constituent pas une preuve directionnelle. Réserve fermée.
