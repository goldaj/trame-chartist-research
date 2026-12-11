# Le deuxième lecteur confirme la perte d’unicité

Comparaison indépendante : au lieu de retrancher un mot à l’autre, deux lecteurs avancent bit par bit et enregistrent si leurs frontières ont divergé. Ils déclarent une collision seulement s’ils atteignent simultanément la fin de deux lectures distinctes.

Les deux méthodes concordent sur **793 dictionnaires**, dont **218** ambigus. La plus longue des chaînes minimales fait **6 bits** : `100100` s’écrit `100|100` ou `10|01|00` avec `{00,01,10,100}`. Le nombre d’annulations du premier algorithme n’est pas assimilé à cette longueur. Ce contrôle confirme le mécanisme de frontière, pas un score BTC.