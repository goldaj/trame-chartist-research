# VALID · Les erreurs du modèle horaire n’améliorent pas la direction du jour suivant

| Précision directionnelle équilibrée | 2020, 363 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,87 % | 55,70 % |
| Erreur probabiliste moyenne de CUT, veille close | 56,87 % | 55,42 % |
| Variation des erreurs CUT entre deux demi-journées | 56,22 % | 55,70 % |
| Heures en hausse observées, sans CUT | 56,15 % | 55,16 % |
| Probabilités CUT avant observation de leur résultat | 55,49 % | 54,84 % |
| Erreur moyenne CUT avec un jour de retard | 55,98 % | 56,26 % |

La moyenne de la veille ne répare **aucune** erreur, demeure sans bascule en 2020 et crée un tort en 2021. Comparer les deux demi-journées fait 2 corrections et 4 torts en 2020, aucune bascule ensuite. Le contrôle retardé, meilleur en 2021, ne reproduit pas ce gain en 2020. Aucune valeur exploitable de ce transfert H+1 → J+1 n’est démontrée pour l’instant.

Les deux sorties sont épinglées ; la fenêtre de 48 heures doit être complète pour tous les bras, expliquant le TWIN 2020 différent de celui des tests à 366 jours. Les réponses horaires utilisées à l’origine du jour étaient toutes closes à ce minuit. Rien ne lit la réponse du prochain jour pendant son émission. Mutation des labels futurs et précontrôle UTC réussis, réserve intacte. [Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), commande `PYTHONPATH=. python check.py frozen_loader.py` depuis la racine des entrées qualifiées.
