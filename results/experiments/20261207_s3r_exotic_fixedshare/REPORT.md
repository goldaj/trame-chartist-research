# H1-432 · FIXEDSHARE : mieux calibrer ne suffit pas à mieux choisir la direction

On ne choisit plus un unique gagnant : chaque décision mélange les probabilités des 41 candidats archivés et de CUT, empreintes inchangées. Le résultat d’une prédiction n’affecte les poids qu’une fois disponible depuis 20 heures. Le mélange conditionnel choisit ses poids selon quatre états de signe et d’expansion ; sa concentration correspond en moyenne à **34,09 experts effectifs** sur 42, pas à une grammaire unique.

| Bras (43 800 origines) | Direction équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Mélange uniforme | 55,670 % | 0,245576 |
| Poids actualisés, sans état | 55,618 % | 0,245531 |
| État de la semaine précédente | 55,625 % | 0,245514 |
| Vrai état, poids actualisés | 55,643 % | 0,245501 |

Le vrai état apporte **+0,025 point** face aux poids globaux, mais **−0,028 point** contre l’uniforme et **−0,072 point** contre CUT (IC [−0,171 ; +0,035] point). Il modifie 613 décisions. Le Brier est nominalement meilleur, cohérent avec le critère surveillé, sans preuve de gain directionnel. La petite différence ne justifie pas de tourner les deux paramètres sur ce même lot.

[Code](../../../research/token_grammar/fixedshare_h1.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Une fixture vérifie la première mise à jour possible et l’absence d’effet des labels futurs ; deux répliques identiques. Réserve fermée.