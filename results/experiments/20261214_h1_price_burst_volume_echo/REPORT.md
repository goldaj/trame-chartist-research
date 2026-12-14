# H1 : un pic de volume après un choc de prix ne bat pas CUT

Sur les **8 760 mêmes heures cibles** de 2021, CUT **53,807 %** de précision équilibrée. Trois fenêtres incomplètes ; une fenêtre complète non admissible au calcul des maxima. Le token principal est activé pour 672 origines (7,67 %) ; il change 397 décisions, dont 170 réparations et 227 dommages.

| Vote | Émissions | Précision équilibrée | Réparations / dommages |
|---|---:|---:|---:|
| Choc puis pic de volume | 672 | 53,155 % | 170 / 227 |
| Pic puis choc | 580 | 53,323 % | 128 / 170 |
| Volume décalé dans l’heure | 345 | 53,769 % | 92 / 95 |
| Rendement de l’heure sur le masque principal | 672 | 52,871 % | 164 / 246 |

Le choc seul fait mieux que le rendement entier **sur le masque principal**, mais les deux restent sous CUT. La permutation et l’inversion temporelle émettent à des dates et fréquences différentes : le tableau ne permet pas de mesurer un effet causal d’ordre. Sur les 43 800 origines, le score principal en repli CUT vaut 55,583 %, sous 55,714 % ; même zéro dommage ne dépasserait pas **56,103 %** dans ce masque. Aucun ajustement ou seuil de remplacement sur ce lot.

Sources épinglées et contrôlées dans le [code](replay.py). Les prix/volumes minute ne disent pas qui a pris l’initiative et ne garantissent pas la chronologie dans chaque bougie. Rejeu `python replay.py ARCHIVE_1MIN_2021 CUT.npz` avec NumPy. Aucun résultat par date ni accès à la réserve.
