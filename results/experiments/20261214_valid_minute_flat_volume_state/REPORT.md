# VALID — « prix plat » ne veut pas dire « sans volume »

Les deux fichiers BTC/USD Bitstamp couvrent sans trou les grilles admissibles après exclusion de la dernière bougie de chaque année. Mais **33,19 %** des minutes 2016 portent un volume nul, contre **0,70 %** en 2021. Toutes ces minutes ont des OHLC plats et leur clôture prolonge exactement la précédente. C'est compatible avec un remplissage par le fournisseur ; cela ne vérifie pas l'absence de transactions à la source.

| Contrôle | 2016 | 2021 |
|---|---:|---:|
| Minutes volume nul | 174 941 | 3 662 |
| Minutes OHLC plates mais volume positif | 161 218 | 11 302 |
| Heures complètes avec les deux états | 8 488 / 8 783 | 1 492 / 8 759 |

Une grammaire apprise sur 2016 qui appelle « silence » toute minute plate amalgame deux états observés dans **96,64 %** des heures, contre **17,03 %** en 2021. Le changement de mélange est important même si la grille est complète. Garder minute absente, volume nul déclaré et prix plat négocié distincts ; comparer avant fit les vocabulaires et leurs taux d'émission par millésime. Ni la cause de ce changement, ni son pouvoir de prévision, ni un rôle buy/sell ne sont établis.

Reproduction : `python valid_minute_flat_volume_state.py` depuis la racine des CSV épinglés. Aucun score, aucune réserve.
