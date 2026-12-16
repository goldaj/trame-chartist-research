# VALID — Une partie des corrections J+1 vient de l’historique des tokens, pas du token du jour

| Corrections par rapport à la grille complète et à TWIN | Paire 2020 | Impaire 2020 | Paire 2021 | Impaire 2021 |
|---|---:|---:|---:|---:|
| Nouvelles corrections possibles du bras décimé | 12 | 13 | 18 | 10 |
| Dont même token aujourd'hui, historique différent | 7 | 6 | 5 | 6 |
| Nouvelles corrections si l'on change juste le token d'entrée | 8 | 11 | 10 | 4 |
| En commun avec le bras décimé habituel | 5 | 7 | 7 | 1 |

Sur les 53 ajouts par bras-année (possiblement recouvrants), **24** arrivent sur un token identique à celui du chemin horaire complet; la différence de prévision ne vient alors pas du symbole courant. Le jour suivant n'est pas le seul objet qui change quand on choisit une phase : l'historique des exemples entrant dans le compteur change aussi. Le témoin qui laisse l’historique intact et modifie uniquement le code à l’inférence égale le bras complet lorsque le token est le même. Sa direction reste sous TWIN pour les deux phases et années (52,54/50,79 % en paire, 54,15/49,17 % en impaire). Les voies à historique propre ne dépassent pas TWIN deux années de suite non plus.

Le plafond conjoint à réponse connue est 69,113/68,802 %, contre 62,958/62,825 % pour la seule grille complète; pas un résultat prédictif. Contrôles UTC et replay du parent passent; réserve fermée. Rejouer avec `PYTHONPATH=. python check.py frozen.py frozen_parent.py frozen_loader.py`, [script de sous-échantillonnage](../20261216_d1_recovery_hour_sampling/check.py) renommé `frozen.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
