# Mémoire causale J+1 : plus de réparations brutes, mais pas de gain équilibré

Sur 1 826 jours, TWIN **54,521 %**. Inverser toutes les 878 décisions de marge ≤2 points donne **48,708 %**. Le routeur à mémoire de 90 jours limite les changements à 113 : 57 réparations et 56 dégradations, mais la BA descend à **54,394 %** après pondération des deux classes. Le delta inclut zéro (IC95 % par semaines [−1,303 ; +1,075] point) et égale le témoin médian de même calendrier et sens prédit.

La mémoire 180 jours change 95 décisions (40 réparations, 55 dégradations), **53,479 %** contre **54,030 %** pour le témoin médian. Aucun des deux horizons de mémoire ne détecte mieux les erreurs dans cette règle. L’embargo garantit que chaque erreur mémorisée a été révélée avant la nouvelle origine ; cette chronologie ne transforme pas le même historique en validation indépendante.

Pas d’extrapolation, ni de retuning ou ouverture de la réserve. Le prochain gain devrait venir d’un état observable qui prédit le **désaccord utile**, et non du seul taux d’erreur passé.

[Protocole](PROTOCOL.md) · [Code](d1_causal_error_memory.py) · [Mesures](metrics.json).