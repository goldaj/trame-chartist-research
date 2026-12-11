# VALID · borne d’adjacence des retournements

Les voisinages à l’intérieur d’un bloc, comptés sans orientation, survivent à son retournement. Avec deux sentinelles, un retournement libre peut réparer au plus deux coupures entre rangs consécutifs ; avec seule sentinelle droite, un retournement ancré peut en réparer au plus une. Ces minorants sont valides sur **5 912 permutations**. Ils sont exacts pour 3 447 coûts ancrés et 3 429 coûts libres, donc ne remplacent pas toutes les distances.

La borne ancrée permet de certifier **5 309 des 5 542** écarts stricts ponctuels quand le coût libre exact est connu. Avec les gardes de première coupe, **6 970 des 9 194** frontières synthétiques sont certifiées au même instant (75,81 %), 1 339 sont retardées et 885 disparaissent. Aucun faux positif. Exemple `1100000` : première coupe au quatrième pas, non certifiée par la borne. Pour un calcul exact, garder le graphe ; utiliser le certificat seulement si on accepte de s’abstenir ou de reprendre le calcul exact en cas d’incertitude.

Deux résultats identiques (`node research/trame_parallel/valid_reversal_breakpoints.js`). Aucun marché ni ajustement ; ce n’est pas une nouvelle grammaire.
