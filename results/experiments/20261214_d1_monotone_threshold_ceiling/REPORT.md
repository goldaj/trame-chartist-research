# J+1 — changer seulement le seuil de TWIN ne suffit pas

Sur 1 826 jours, **54,521 %** pour TWIN. Même avec les réponses connues à l'avance, le meilleur seuil global monte seulement à **54,571 %** sur la marge p−prior (gain 0,051 point). Un seuil global directement sur p atteint au mieux 53,615 % : il peut être moins bon que TWIN, qui tient compte du prior. En donnant à l'oracle un seuil différent par année, les deux classements culminent à **56,408 %**. Les labels circulairement décalés atteignent en médiane 55,10 % avec cinq seuils sur la marge ; l'intervalle de témoins ne constitue pas un test de validation.

Ces bornes ne concernent que les recalibrations monotones qui gardent l'ordre des scores au sein d'une année et appliquent un seul seuil annuel. Elles ne limitent pas une règle utilisant un signal de contexte qui reclasserait les jours. Conclusion : chercher un changement d'ordre fondé sur une information distincte plutôt que réajuster l'intercept seul.

Aucun modèle causal produit, aucun seuil oracle divulgué ni utilisé. Deux fixtures, dont une égalité de scores, passées. Reproduction : `python d1_monotone_threshold_ceiling.py` depuis la racine des sorties gelées ; réserve fermée.
