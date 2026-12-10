# WORLD — l’or déjà connu n’améliore pas le prochain bloc BTC dans ce test

On utilise le dernier signe or effectivement disponible à l'origine, sans utiliser le signe futur de l'or. La probabilité du statut « nouveau payload » ne change pas. Résultat après ajustement avant juillet 2021 :

- **H+1 :** le coefficient or est **exactement zéro**. Avec ou sans l'or, le modèle choisit le même coefficient sur l'ancien signe BTC. Il obtient 1 203 blocs BTC exacts contre 1 249 sans correction, avec une perte log également plus mauvaise (2,56423 contre 2,56096 bits). Le token complet gagne deux places au total dans le top 20, 928 contre 926 ; ce petit changement n'est pas attribuable à l'or.
- **J+1 :** l'or réduit légèrement la perte probabiliste (2,62964 contre 2,63196 bits), mais fait **46 blocs exacts contre 47**, sans changement du top 20 du token monde (42). Seulement 89 dates d'ajustement et 184 de comparaison.

Le gain du couplage des deux signes **futurs** ne démontre donc pas une valeur prédictive du dernier signe or observé. Ce test n'exclut ni les historiques, ni les relations de régime, mais ne justifie pas de promouvoir ce coefficient. La cible est le bloc discret, pas la direction du BTC.

[Protocole avant fit](https://github.com/goldaj/trame-chartist-research/commit/36ec0576690689a7ec687b615fb95ae68fa83ade), alignement exact avec la ligne précédente et deux exécutions identiques. Réserve fermée ; code `research/trame_parallel/world_lagged_gold_tilt.py`.
