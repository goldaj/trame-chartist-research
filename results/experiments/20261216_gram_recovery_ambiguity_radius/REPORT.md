# GRAM · Un seul saut plausible suffit à effacer les dates de coupure

| Nombre maximal de grands sauts supposé | Chemins admissibles | Issues déterminées | Dont dates certaines | Erreurs si l'on applique le filtre malgré un budget non démontré |
|---|---:|---:|---:|---:|
| 0 | 729 | 729 | 52 | 802 / 3 780 certificats |
| 1 | 3 645 | 1 771 | 0 | 376 / 2 685 |
| 2 | 8 505 | 1 638 | 0 | 152 / 1 790 |
| 3 | 12 825 | 896 | 0 | 46 / 942 |
| Tout le catalogue | 15 625 | 287 | 0 | 0 / 287 |

Les **52 dates de coupure** certifiées dans le catalogue étroit ont chacune une autre issue compatible dès qu’on autorise un seul pas d’amplitude 2. Observer la même bougie et les deux mêmes points ne suffit donc pas à établir une date. Pour les absences de coupure, la marge peut aller jusqu’à quatre sauts avant la première contradiction, ou n’avoir aucune contradiction dans le catalogue. Le tableau compare les mêmes observations et le même arbre, pas le meilleur arbre réentraîné à chaque budget.

Proposition de token : **date certaine / absence certaine / issue ambiguë**, avec la marge d’ambiguïté conservée séparément quand la classe de trajectoires est réellement justifiée. Ne pas traiter une conjecture sur la taille des pas comme une garantie de marché. [Protocole](PROTOCOL.md) · [Code](check.js) · [Comptes](results.json), commande `node check.js`. Aucun prix ni score ni réserve.
