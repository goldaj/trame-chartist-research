# H1 : le gain de compression appris ne détecte pas les bonnes corrections

Sur **8 760 mêmes heures cibles** en 2021, CUT **53,807 %**. 8 704 fenêtres binaires complètes après exclusion de trois fenêtres incomplètes et 53 fenêtres comportant un vrai zéro. L’ordre deux avec crédit uniquement sur contexte déjà vu produit 10 797 tokens et un vote strictement précoce non nul sur **1 789 heures**. C’est le masque d’essai, pas le nombre de décisions modifiées.

| Lecture sur le masque d’essai, repli CUT ailleurs | BA | Réparations / dommages |
|---|---:|---:|
| Ordre deux, crédit appris | **53,077 %** | 443 / 508 |
| Ordre un, crédit appris | 53,537 % | 320 / 344 |
| Ordre deux, gain brut | 53,361 % | 218 / 257 |
| Uniforme sans apprentissage | 53,604 % | 247 / 265 |
| Coupure fixe, même signe lu | 53,226 % | 312 / 363 |
| Rendement entier sur le même masque | 52,704 % | 474 / 571 |

Les témoins à signe nul reviennent à CUT sur le même dénominateur ; leurs nombres d’émissions non nulles à l'intérieur du masque diffèrent et sont documentés dans [metrics.json](metrics.json). Le candidat modifie 951 décisions, dont 65 erreurs nettes. Globalement il atteint **55,571 %** en repli vs CUT **55,714 %** ; même zéro dommage ne dépasserait pas **56,728 %** pour les réparations effectivement proposées. La bonne compression locale n'identifie donc pas ici les cas à corriger.

[Contrôle synthétique](../20261214_gram_context_gain_neutrality/REPORT.md), deux fixtures de démarrage, archive et référence épinglées ; code `python replay.py ARCHIVE_1MIN_2021 CUT.npz` (NumPy). Fenêtre d'entrée finie une heure avant l’origine UTC. Aucun fit ou accès à la réserve.
