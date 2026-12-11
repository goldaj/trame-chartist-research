# VALID · Avant de changer de grammaire : combien d’erreurs peut-on réparer ?

Pool fixé d’avance : neuf grammaires consécutives, et sensibilité à 36 bras en incluant durée, volume et correction locale. Chaque chiffre est pondéré par classe, sur les mêmes 43 800 heures et 1 826 jours. L’« oracle » voit la bonne réponse et modifie uniquement les erreurs que l’un des bras pourrait réparer. C’est un plafond historique **non exploitable**, pas un modèle.

| Horizon, pool | Référence | Désaccord pondéré avec la référence | Plafond avec réponse connue |
|---|---:|---:|---:|
| H+1, neuf bras | 55,714 % CUT | 1,683 % | **56,469 %** |
| H+1, 36 bras | 55,714 % CUT | 2,463 % | **56,868 %** |
| J+1, neuf bras | 54,521 % TWIN | 17,883 % | **62,784 %** |
| J+1, 36 bras | 54,521 % TWIN | 23,053 % | **64,844 %** |

**H+1 :** aucune règle de choix dans ces pools ne peut atteindre 60 % sur ce lot. Même si tous les désaccords du pool élargi étaient des réparations, le plafond serait 58,178 %. Il faut d'abord de nouvelles prévisions qui se distinguent davantage de CUT.

**J+1 :** 152 jours réparables parmi 325 désaccords du pool principal, et 189 parmi 420 dans celui élargi. Basculer sans savoir quand dégraderait la référence : seuls 46,21 % et 44,78 % du poids des désaccords sont réparables. Pour atteindre 60 % sans perdre de bonnes décisions, il faudrait récupérer **66,31 %** des erreurs réparables du pool principal ou **53,08 %** du pool élargi. Prochain pas : préenregistrer une seule règle causale et un témoin retardé sur J+1, pas retoucher les seuils sur ce lot.

Mêmes dates, cibles, seuils et références vérifiés à l'identique ; égalité gain = réparations − dégradations contrôlée pour les 72 bras. Deux replays, aucun nouvel ajustement, réserve 2022–26 fermée. Commande `python research/trame_parallel/valid_grammar_routing_coverage_ceiling.py`.
