# H+1 : même le meilleur seuil a posteriori ne dépasse pas CUT

**Aucun des 3 382 seuils de bascule non vides ne bat CUT (53,813 %)** sur les 8 759 origines 2021. Le meilleur choix avec ce classement est de ne rien changer. Les quatre experts restent gelés ; la recherche sur tous les seuils sert uniquement de diagnostic, pas au choix d'une règle de prévision.

| Budget sur 3 382 désaccords | Bascules | Réparées | Score du rang | Plafond avec réponses au même budget |
|---|---:|---:|---:|---:|
| 1 % | 33 | 10 | 53,665 % | 54,195 % |
| 5 % | 169 | 58 | 53,207 % | 55,770 % |
| 10 % | 338 | 132 | 52,987 % | 57,727 % |
| 20 % | 676 | 307 | 53,178 % | 61,641 % |
| 50 % | 1 691 | 815 | 53,350 % | 72,267 % |
| 100 % | 3 382 | 1 598 | 52,132 % | 72,267 % |

Le seuil n’est donc pas le goulet de **ce** routeur : l’ordre ne place pas les bonnes corrections suffisamment haut. Le témoin sens CUT seul n’a que deux seuils non vides (groupes d’égalités), qui échouent également. Priorité aux informations permettant de distinguer les bonnes bascules, pas à une nouvelle valeur du seuil sur les mêmes données. Rejouer avec les [entrées du routeur conjoint](../20261214_valid_h1_joint_context_router/REPORT.md), réserve fermée.