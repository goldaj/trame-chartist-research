# H1-678 RANDOMWIDTH : agrandir la couche ne rend pas les directions plus justes

Même token de huit ratios, 24 ou 96 projections non linéaires aléatoires gelées avec une graine commune ; seuls les poids de sortie apprennent. Les 24 projections sont un sous-ensemble des 96. La comparaison croise capacité et 4 ou 32 pas de descente sans ajuster ces paramètres sur les résultats.

| Largeur | 4 pas : direction / Brier | 32 pas : direction / Brier |
|---|---:|---:|
| 24 | 55,620 % / 0,245554 | 55,616 % / 0,245552 |
| 96 | 55,627 % / 0,245539 | 55,589 % / 0,245537 |
| Ridge sur huit champs | 55,664 % / 0,245572 | — |
| CUT intact | 55,714 % / 0,245642 | — |

À 96 neurones, 32 pas améliorent légèrement Brier mais changent 89 décisions et perdent 0,038 point de direction face à 4 pas, IC 95 % [−0,077 ; +0,001]. Le bras 96 × 32 est à −0,125 point de CUT [−0,321 ; +0,070] sur 43 800 origines, sans gain établi. Les deux replays prennent environ 2,10 et 1,97 secondes CPU (système inclus), bien sous le plafond de 60 s chacun. Cette expérience isole les projections gelées et la convergence de leur sortie ; ce n'est pas un test de plus gros réseau entraîné de bout en bout.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/randomwidth_h1.py). Rejeu : `python research/token_grammar/randomwidth_h1.py exotic678/a` avec dépendances projet et BLAS mono-thread. Fixtures d'emboîtement, objectif décroissant, perturbation future et deux artefacts privés exacts. IC mensuels par 2 000 tirages et hachages dans les métriques. G1/G2/CX96 non rejoués, CUT apparié. Aucun accès aux réserves ni marchés.
