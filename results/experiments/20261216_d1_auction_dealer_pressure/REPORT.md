# J+1 · Le déplacement vers les dealers change trop peu de prévisions

| Précision directionnelle équilibrée | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Hausse dealers + baisse du ratio, ou hausse dealers seule | 57,060 % | **55,698 %** |
| Baisse du ratio seule ou calendrier seul | 56,909 % | 55,430 % |
| Double seuil absolu appris sur 2015–2019 | 56,652 % | **55,698 %** |
| Plafond oracle sur les désaccords admissibles | 57,620 % | **55,698 %** |

Le token relatif qui combine part des dealers et variation du ratio autorise **deux corrections et un tort** à partir de deux adjudications en 2020 ; il ne fait aucune bascule en 2021. Dans ces fenêtres, la part des dealers seule prend exactement les mêmes décisions : aucune valeur ajoutée du ratio. La seule adjudication au double seuil absolu sur ces deux ans n’a déclenché aucune décision admissible. Sur les fenêtres calendaires, 34 origines tombent en 2020 et 36 en 2021, avec 6 et 1 désaccords admissibles. Une adjudication de décembre 2020 contribue aux deux années ; il n’y a que 24 publications distinctes.

L’échantillon ne permet pas de confirmer une amélioration, et même l’oracle limité à cet expert et à ces fenêtres reste sous 60 %. [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json), commande `PYTHONPATH=. python check.py frozen_pressure.py frozen_parent.py frozen_loader.py AUCTIONS` avec les [deux archives gelées](../20261216_world_treasury_7y_mix_train/REPORT.md). Contrôle UTC passé, réserve fermée.
