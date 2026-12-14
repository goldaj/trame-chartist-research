# VALID : le veto interannuel évite les erreurs de l’arbre, mais ne trouve aucune correction

Portefeuille compact choisi uniquement à partir de la présence des désaccords en **2017** ; différentes branches possibles à chaque origine. Arbre entraîné sur 7 052 heures / 323 jours éligibles de 2017, puis les feuilles proposées sont contrôlées en 2018 seulement. Sur chaque horizon, deux des huit feuilles proposent de remplacer la direction ; **aucune des deux ne passe** la borne inférieure par mois en 2018.

| Décision en MONITOR 2019–21 | H+1, 26 273 h | J+1, 1 095 j |
|---|---:|---:|
| CUT/TWIN | 55,969 % | 55,062 % |
| Majorité du petit menu | 55,833 % | 54,025 % |
| Arbre 2017 sans contrôle | 55,178 % | 54,179 % |
| Arbre avec veto 2018 | 55,969 % | 55,062 % |

L'arbre sans veto ajoute **192 erreurs nettes à H+1** et **17 à J+1**. Le veto empêche ces erreurs en n’activant rien, pas en sélectionnant les bonnes corrections. Il s’agit d’un garde-fou utile contre un apprentissage séduisant sur une seule période, pas d’un gain prédictif. Changer d’expert reste possible à chaque prévision : c’est la confiance dans la règle qui a été testée hors entraînement, non la fréquence autorisée de changement. Ne pas assouplir les conditions après observation de ce lot.

Six heures écartées sur historique discontinu. Cibles de FIT fermées avant CAL et de CAL fermées avant MONITOR (assertions exécutées). Les [agrégats](metrics.json) donnent les révisions pour chaque feuille proposée et les intervalles par mois. Rejeu `python replay.py RACINE REGISTRE.json CARTE_NATIFS.json` avec NumPy/scikit-learn et la [carte native](../20261214_valid_full_menu_sparse_router/REPORT.md). Réserve fermée.
