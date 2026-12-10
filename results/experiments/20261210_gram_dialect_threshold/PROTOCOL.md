# GRAM · DIALECTE-DE-SEUIL

Chaque lettre associe un rang d’amplitude, un événement binaire à expliquer, et un contexte binaire. Un seuil d’amplitude ne convient que si les rangs de la classe 0 sont tous inférieurs à ceux de la classe 1. Couper au premier préfixe où aucun seuil commun ne convient, mais les deux contextes acceptent encore chacun un seuil et ont vu les deux classes. Comparer à l’échec global seul et à des contextes donnés par la parité de position. Énumérer tous les 20 736 mots de quatre lettres et, séparément, 4 096 phrases de dix lettres à graine fixée. Aucun prix ni apprentissage.

Le contrôle à trois rangs ne peut produire que des contacts : deux seuils locaux pleinement renseignés ont besoin d’au moins quatre niveaux ordonnés pour s’exclure par une inversion stricte. Après ce résultat, répéter sur quatre rangs (65 536 mots complets de longueur quatre et 4 096 mots déterministes de longueur dix), sans changer la règle. Pas de prix.
