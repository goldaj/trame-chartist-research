# H1-776 · VIEWCONTRACT

Une correction n'intervient que là où deux vues du même passé (heures alternées) signent dans le même sens. Sur les 43 056 fenêtres ajustées, 21 764 (50,55 %) donnent une correction non nulle, d'amplitude médiane de 0,348 point de probabilité. Cela modifie la direction sur 486 des 43 800 origines. CUT produit toujours une direction ailleurs.

| Variante | Exactitude équilibrée | Corrections / dégradations |
|---|---:|---:|
| CUT | 55,714 % | 0 / 0 |
| Contrat pair/impair | 55,628 % | 224 / 262 |
| Moyenne | 55,445 % | 575 / 694 |
| Demi-moyenne | 55,648 % | 312 / 342 |
| Concaténation | 55,425 % | 1 185 / 1 313 |
| Même contrat, demi-fenêtres contiguës | 55,697 % | 243 / 251 |

Le contrat améliore la moyenne brute de +0,183 point (borne corrigée +0,040), mais sa demi-moyenne témoin, plus prudente, et le découpage contigu font mieux en brut. Face à CUT : −0,086 point, IC mensuel 95 % [−0,1753 ; −0,0005], donc aucun avantage établi ; Brier 0,245629 vs 0,245642 CUT et 0,245602 pour la demi-moyenne. Le gain contre la moyenne seule ne peut pas être attribué à l'accord plutôt qu'à la réduction de l'amplitude.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/viewcontract_h1.py) · [Métriques et empreintes](metrics.json). Deux relectures CPU identiques (1,53 et 1,37 s), invariance au futur vérifiée. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.viewcontract_h1 exotic776/a` puis `b`, avec comparaison des sorties agrégées et privées. Réserve fermée.
