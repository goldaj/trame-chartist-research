# GRAM · Le signe d’un ratio peut rester indéterminé même quand ses deux jambes sont certaines

Sur 1 166 transitions de l'[archive Banque du Canada](https://www.bankofcanada.ca/valet/observations/group/FX_RATES_DAILY/json?start_date=2017-05-01&end_date=2021-12-31), on suppose ±un demi-pas du dernier chiffre affiché. Calcul exact en fractions ; zéro exact n’est pas assimilé à une baisse certaine.

| Cote | Zéros apparents | Signes non certifiés à un pas | À cinq observations |
|---|---:|---:|---:|
| CAD par USD | 5 | 33 | 15 |
| CAD par CHF | 8 | 23 | 15 |
| CAD par JPY | 98 | 271 | 94 |
| CHF par USD | 0 | 35 | 17 |
| JPY par USD | 0 | 287 | 105 |

Pour le ratio CHF/USD, **34 des 35** incertitudes de signe surviennent alors que les deux mouvements individuels sont chacun certifiés : savoir que les jambes montent ou baissent ne suffit pas à savoir laquelle bouge le plus. Pour le ratio JPY/USD, c'est **192 sur 287**. Doubler la largeur fait passer les incertitudes à 85 et 530, ce qui rappelle la dépendance à la précision conventionnelle. L'inverse exact retourne le signe et garde les indéterminations ; re-quantifier l'inverse à la même précision absolue change la relation dans 15 transitions CAD/USD et 7 CAD/CHF.

Ne pas importer ces seuils comme ticks réels ou garanties de publication. Les taux sont des moyennes indicatives, la borne d’erreur est une hypothèse de lecture du fichier, et aucune direction BTC n’est prédite. Réserve fermée ; aucune date de cas ni valeur publiée.
