# D1-341 · LEASETREE : autre décodeur, mêmes données

Le petit arbre non bayésien (au plus quatre feuilles) choisit des seuils uniquement sur le passé et ajoute une correction au score TWIN. Il reproduit exactement une interaction sur la fixture. Sur 1 826 jours BTC, changer de décodeur ne rend pas les paires de chocs opposés plus utiles.

| Décodeur | Marges seules | Marges + paires |
|---|---:|---:|
| Ridge | 54,283 % | 54,537 % |
| Arbre | 53,029 % | 52,563 % |

**TWIN : 54,521 %.** L’arbre avec paires perd 1,974 point face à Ridge sur les mêmes paires, IC mensuel apparié descriptif [−3,672 ; −0,304] points. L’arbre avec paires change 344 décisions contre 134 pour Ridge, et dégrade aussi le Brier : 0,249383 contre 0,247721. Les petits gains bruts de l’ancien essai ne passent pas à ce décodeur ; l’échec ne permet pas de rejeter les arbres en général. L’arbre a utilisé quatre feuilles sur 50 des 56 mois ajustés avec paires et sur 48 sans paires.

Répliques Ridge bit à bit de D1-339, tests de capacité et de causalité, puis deux exécutions identiques. [Code](../../../research/token_grammar/leasetree_d1.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Réserve fermée ; aucun ajustement sur les résultats de cette comparaison.