# H+1 : le masque Fed ne cible pas mieux les erreurs sur avril–novembre

Voici le maximum si chaque erreur CUT dans les 24 heures suivant une publication signalée était corrigée sans aucun dégât :

| Lot | Éditions activées / admissibles | Erreurs accessibles | Gain d'oracle | Témoin médian |
|---|---:|---:|---:|---:|
| Janvier–mars | 9/11 | 106 | +0,241 pt | +0,238 pt |
| Avril–novembre | 22/34 | 252 | +0,577 pt | +0,580 pt |

Le témoin (mois et heure UTC identiques, 4096 permutations) atteint ou dépasse la valeur observée dans 62,9 % des tirages du second lot. Dans les deux lots combinés, le plafond sur les 43 800 origines serait **56,533 %** contre CUT **55,714 %** ; aucun prédicteur n'a été testé. La publication du 12 novembre est exclue des activations H+1 faute d'une heure attestée, mais sert au calcul numérique de la semaine suivante. Les heures de réception ne sont pas connues. Réserve fermée.

Rejouer `python check.py <sorties gelées CUT> <onze CSV mensuels H.4.1 de janvier à novembre 2021>` avec les millésimes des rapports WORLD. Ne pas traiter des répétitions horaires d'une édition comme indépendantes.