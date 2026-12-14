# GRAM — Une boucle de comparaisons peut être fabriquée par les horloges

Prendre la dernière heure **commune à chaque paire** semble prudent mais les trois arêtes ne partagent pas nécessairement la même date. La fixture fait apparaître A > B > C > A, alors qu’aucun instantané n’a ce cycle. Comparer les dernières valeurs séparées empêche la boucle arithmétique, mais ne rend pas les observations simultanées.

| Méthode | Arêtes émises | Arêtes contredites au même instant | Boucles sur 4 096 |
|---|---:|---:|---:|
| Dernière observation commune par paire | 11 495 | 534 | 7 |
| Dernière observation par série | 11 528 | 365 | 0 |
| Intervalles simultanés certifiés | 9 926 | 0 | 0 |

La troisième méthode garde une relation partielle, fondée sur une borne de variation **connue en simulation** ; 1 822 trajectoires ont au moins une paire incomparable. Le futur modifié ne change aucune émission déjà produite. Éviter d’incorporer une boucle paire par paire comme signal d’arbitrage ou information distincte sans contrôler les dates. À défaut de borne de vitesse vérifiée en marché, utiliser au minimum horloges jointes, masques et témoins ; un max empirique n’est pas une garantie. Aucun score de marché.

Gel `c768af8a0224e6c1962abb996fedb2f4c5215baf`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py` (NumPy).
