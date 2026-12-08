# D1-594 DISAGREEMENTLEDGER : le bon choix local reste hors de portée

Deux prévisions chronologiques déjà produites, TWIN et le réseau frugal D1-593. On autorise une bascule seulement si les résultats connus des désaccords dans un régime d'amplitude comparable donnent au moins 60 % de succès sur huit cas. On n'utilise pas les jours d'accord pour créer artificiellement du support, ni les labels dans l'embargo de 20 jours.

| Bras | Direction J+1 équilibrée | Brier | Corrections / dégradations face à TWIN |
|---|---:|---:|---:|
| Routage par même régime passé | 54,928 % | 0,247707 | 22 / 12 |
| Routage sans régime | 54,962 % | 0,247694 | 26 / 15 |
| Routage avec régime opposé | 55,046 % | 0,247697 | 22 / 10 |
| Réseau seul | 55,064 % | 0,247841 | 44 / 29 |
| Moyenne probabiliste | 54,191 % | 0,247780 | — |
| TWIN | 54,521 % | 0,247736 | — |

Les deux modèles ne divergent que sur 73/1 826 jours. Le filtre aligné a assez de cas pour 45 d'entre eux et bascule 34 fois. L'écart aligné vs TWIN est de +0,407 point avec IC 95 % [−0,244 ; +1,103], donc non établi. Il bat la moyenne probabiliste (+0,737 point) mais pas le filtre sans régime ni le réseau fixe. Même en choisissant a posteriori le bon des deux à chaque désaccord, le **plafond rétrospectif est 56,767 %**, bien sous 70 %. Cette paire ne justifie donc pas de rechercher un sélecteur plus sophistiqué en espérant atteindre l'objectif. Il faut d'abord de nouveaux modèles qui rectifient d'autres erreurs. Le petit réseau est repris après observation de son score publié : aucune confirmation indépendante.

[Protocole avant analyse](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/disagreementledger_d1.py). Rejeu : régénérer `daily593/a` avec [l'outil précédent](../../../research/token_grammar/trainablewidth_d1.py), puis `python research/token_grammar/disagreementledger_d1.py daily594/a`. Fixtures de maturité, inversion du contexte, seuil minimal et perturbation future, deux replays privés exacts. IC mensuels par 2 000 tirages et hachages dans les métriques. G1/G2/CX96 non rejoués, TWIN apparié. Aucun accès aux réserves ni marchés.
