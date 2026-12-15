# Archive officielle GLD récupérée et premier test reproduit à l’identique

Le lien Historical Archive de la [page du sponsor](https://www.spdrgoldshares.com/usa/gld/) a téléchargé le XLSX via Chrome. La requête HTTP directe avait expiré. Classeur de 546 083 octets, SHA-256 `5d465c2c13ca78a6e90651e5a8d4e5dd55ab34079616ac72b6d0fab359e566a1`, différent du premier lot (fichier entier d’une autre édition). La feuille américaine porte explicitement les champs Date et Closing Price, distincts du NAV et du milieu de cotation.

Après exclusion des dates à partir de 2022 et de 154 jours explicitement fériés, 4 309 clôtures du 18 novembre 2004 au 31 décembre 2021 sont conservées. Le code exact du premier pilote est rejoué en changeant uniquement l’empreinte du classeur. **Toutes les métriques publiées sont identiques, sans aucune différence dans le JSON** : sur les 756 séances évaluées, 51,470 % rendement et 51,522 % grammaire stricte. Cela reproduit le résultat, pas une preuve d’égalité cellule par cellule des deux éditions : l’ancien fichier brut n’était pas disponible pour comparaison individuelle. Rien ne change dans le verdict d’absence de gain confirmé.

Aucune valeur du classeur n’est redistribuée. La reprise du pilote sur cette source officielle est débloquée, sans accès aux prix de la réserve.
