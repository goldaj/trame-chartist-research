# J+1 : il faudrait au moins six corrections de plus dans les jours sans données

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). Les [scores de couverture](../20261212_valid_erasure_full_cohort_fallback/METRICS.json) et [corrections par classe](../20261212_valid_erasure_month_influence/METRICS.json) admettent **une seule** table entière compatible à la précision publiée. Les 36 jours incomplets comptent 16 non-hausses et 20 hausses ; le repli TWIN y fait 15 bonnes décisions et **21 erreurs** (5 non-hausses et 16 hausses). Rien n’est changé dans les 147 autres jours.

| Remplacement fictif du repli, mêmes 183 jours | Précision équilibrée |
|---|---:|
| Garder TWIN, règle actuelle gelée | 57,08 % |
| Toujours « non-hausse » lors d’un manque | 57,82 % |
| Toujours « hausse » lors d’un manque | 59,25 % |
| Tous les jours manquants corrigés à la perfection | 68,34 % |

Pour atteindre 60 % **en valeur brute sur ce seul semestre**, il faudrait réparer **au moins 6 des 21 erreurs** (28,57 %) sur les jours incomplets sans en introduire, ou **au moins 7 réparations** en faisant une nouvelle erreur. Cela justifie de mesurer la couverture sur un autre lot, pas de choisir « hausse » après coup. L’oracle montre la place disponible, pas une compétence mesurée. 31 jours manquants appartiennent au même mois : la contrainte n’est pas une estimation transportable.

Rejeu : `python check.py FICHIER_COUVERTURE_JSON FICHIER_PAR_CLASSE_JSON`. Arithmétique rationnelle pour le seuil et les choix entiers, tolérance 1e−12 pour rapprocher les chiffres publiés. Aucun modèle refait, aucun cas lu ou publié, aucune réserve ouverte.
