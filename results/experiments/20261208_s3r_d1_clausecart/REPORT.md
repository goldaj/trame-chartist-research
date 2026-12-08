# D1-585 CLAUSECART : laisser l'arbre choisir ses mots dégrade la prévision

On ne change pas la grammaire de D1-580 : quatre signes de sommes de corps H1. On change le décodeur, avec un arbre qui choisit sur l'entraînement quel mot et quel seuil séparent le mieux les erreurs de TWIN. Deux témoins de même taille imposent les mots de début ou de fin. Tous les arbres produisent quatre feuilles dans les 56 plis.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Arbre libre | 52,124 % | 0,248667 |
| Arbre ordonné, champs récents | 53,522 % | 0,248238 |
| Arbre ordonné, champs anciens | 53,082 % | 0,248558 |
| Ridge sur les quatre mêmes signes | 53,673 % | 0,248137 |
| TWIN intact | 54,521 % | 0,247736 |

Sur 1 826 jours (1 706 ajustables), l'arbre libre rectifie 153 décisions et en dégrade 188 face à TWIN. Écart −2,397 points, IC 95 % mensuel [−4,448 ; −0,442]. Il est aussi derrière le témoin récent de −1,399 point [−2,538 ; −0,340] et Ridge de −1,549 point [−2,959 ; −0,126]. La racine utilise le troisième ou quatrième champ dans 48/56 plis. Autoriser la sélection des champs ne paie donc pas ici, même à quatre feuilles. Ce résultat porte sur un seul token et ne rejette pas les arbres en général.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/clausecart_d1.py). Commande depuis la racine avec dépendances projet et BLAS mono-thread : `python research/token_grammar/clausecart_d1.py daily585/a`. Fixtures de branches, égalités, feuilles trop petites et futur modifié réussies. Deux replays exacts, bootstrap mensuel 2 000 tirages et hachages dans les métriques. G1/G2/CX96 non rejoués, TWIN comparable au même horizon. Aucun accès aux réserves ni marchés.
