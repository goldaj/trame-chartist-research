# WORLD · Stress financier : changement de formule en mars 2020

Pour le token macro, distinguer trois horloges : semaine de marché, parution originale et changement de formule. La [note officielle du 26 mars 2020](https://www.stlouisfed.org/on-the-economy/2020/march/financial-stress-index-version-2) documente la version 2 : elle met des variations quotidiennes de taux et prix d'actions, plutôt que leurs niveaux, dans le calcul des composantes principales. La [première publication ALFRED](https://alfred.stlouisfed.org/series?seid=STLFSI2) est également datée du 26 mars, bien que l'historique reconstruit commence en 1993.

## Contrôle de fuite et de rupture

- La version d'époque [STLFSI](https://fred.stlouisfed.org/series/STLFSI) s'arrête sur la semaine du 13 mars 2020, valeur −0,070, mise à jour le 19 mars à 9 h CDT (14 h UTC). Ne pas mettre ce chiffre au vendredi d'observation.
- La note du 26 mars donne un stress révisé proche de +5,8 pendant la crise, alors que le dernier niveau original reste proche de −0,1. Ce n'est pas une variation hebdomadaire −0,1 → +5,8 d'une seule série homogène : versions et semaines ne sont pas strictement identiques.
- Déjà en août 2011, la reconstruction 2.0 dépasse zéro (~+1,2 au pic) tandis que l'original reste sous zéro. Réinjecter le signal v2 dans TRAIN convertirait une reconstruction publiée en 2020 en signal d'époque et pourrait modifier le signe du régime.

## Règle de reprise

Jusqu'au premier vintage v2, utiliser seulement la v1 alors disponible. Conserver un champ version/méthode ; pas de différence à cheval sur le changement. À défaut d'heure du lancement vérifiée, n'ouvrir la v2 qu'après le 26 mars local, soit le 27 mars 05:00 UTC pour ce lot documentaire ; qualifier ensuite chaque vintage hebdomadaire séparément. Pas de calcul à partir des v3/v4 ultérieures, aucun fit BTC, réserve fermée.
