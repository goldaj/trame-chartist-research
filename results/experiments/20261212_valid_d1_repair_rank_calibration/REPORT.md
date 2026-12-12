# VALID · Le classement des réparations J+1 disparaît à mois et direction identiques

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py) · [Sélecteur rejoué](../20261212_d1_preq_selective_repair/REPORT.md). Les deux maxima et les 311 désaccords éligibles ont été reproduits ; 137 étaient des erreurs de TWIN. Précontrôle UTC réussi.

| Probabilité de réparation | Brier conditionnel (bas = mieux) | AUC brute | AUC même mois et direction TWIN |
|---|---:|---:|---:|
| Fréquence passée avec le même embargo | 0,24920 | 41,40 % | 50,00 % |
| Signe et marge | 0,25021 | 48,43 % | 50,87 % |
| Signe, marge, provenance et nombre des désaccords | 0,25215 | 53,12 % | **50,48 %** |

Comparer à mois et direction identiques laisse **519 paires** dans 38 strates mixtes sur 72. Le dernier bras obtient 51,97 % sur 152 paires en 2020, et 50,29 % sur 350 en 2021 ; 2018 et 2019 n’en comptent que 2 et 15 (100 % et 33,33 %). Le placebo apparié atteint au moins le score observé dans **47,45 %** des 999 permutations ; ce n’est pas un seuil de preuve sous dépendance temporelle. Biais moyen de probabilité du bras complet : +3,13 points, contre +0,53 pour signe/marge et −1,90 pour la fréquence passée.

**Décision :** le zéro bascule ne cache pas un bon classement local dans ce test. L’avantage apparent de l’AUC brute n’est pas établi comme signal à mois et direction fixés, et le Brier conditionnel empire. Ne pas relâcher le seuil du pilote pour créer un gain apparent. Chercher une caractéristique observable qui distingue les erreurs à l’intérieur des mêmes contextes, avant de tuner l’arbitre. Aucun score prédictif nouveau, aucun cas publié, aucune réserve ouverte.
