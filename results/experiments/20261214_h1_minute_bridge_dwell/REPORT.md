# H1 : le temps passé d'un côté de la corde ne bat pas le comptage

Sur les **8 760 mêmes heures cibles de 2021**, CUT donne **53,807 %** de précision équilibrée. 8 757 entrées ont leurs 60 minutes exactes ; 8 646 émettent un vote de persistance. Tous les bras reviennent à CUT hors de ce masque et s’abstiennent en cas d’égalité.

| Règle | Précision équilibrée | Réparations | Dommages |
|---|---:|---:|---:|
| Longueur du plus long séjour | 50,217 % | 2 035 | 2 351 |
| Nombre de minutes de chaque côté | 50,316 % | 2 010 | 2 318 |
| Somme des écarts | 50,190 % | 2 031 | 2 350 |
| Signe de la pente | 47,231 % | 2 261 | 2 838 |

Les 2 035 réparations théoriques suffiraient pour un plafond de 60,365 % sur le référentiel global, **si** un arbitre les reconnaissait et rejetait tous les dommages. Pour atteindre 60 % il faudrait capter au moins 92,16 % du gain théorique pondéré sans aucun dommage. Le vote réel dégrade le résultat : ce plafond n'est donc pas un nouveau signal validé.

Entrée : 60 minutes consécutives clôturées au plus tard une heure avant l’origine ; aucune bougie 2022 lue comme entrée. Fichiers et empreintes fixés dans `replay.py` ; pas d’estimation de réception à la bourse, de fit ni de test confirmatoire. Code reproductible sous Python + NumPy ; passer en arguments l’archive minute et les références gelées. Aucun prix ni résultat par cas publié.
