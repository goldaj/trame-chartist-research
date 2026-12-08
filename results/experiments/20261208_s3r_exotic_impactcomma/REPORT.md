# H1-699 IMPACTCOMMA — ponctuation par désaccord amplitude/volume

**Pas de gain.** À H+1, fermer une phrase quand la fourchette et le volume s'écartent en sens opposés de leurs médianes précédentes atteint 55,609 %. Les témoins perdent aussi face à CUT ; ni le classement ni le Brier n'indiquent d'avantage sur la ponctuation au volume seul ou régie par le témoin décalé.

| Variante | Équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 / 0 |
| Marges seules | 55,673 % | 0,245625 | 217 / 238 |
| Ponctuation décalée | 55,640 % | 0,245556 | 591 / 626 |
| Volume fort seul | 55,637 % | 0,245562 | 606 / 642 |
| Désaccord amplitude/volume | 55,609 % | 0,245572 | 578 / 627 |

43 800 origines, 43 056 ajustées, 41 713 avec une virgule. 42 672 vecteurs changent contre le témoin décalé. Delta vs CUT −0,105 point, IC mensuel 95 % [−0,253 ; +0,046] ; contre volume seul −0,029 [−0,149 ; +0,096] ; contre témoin décalé −0,031 [−0,157 ; +0,088]. Le volume seul produit un type constant lorsque la virgule est présente ; ses marges sont les mêmes. Ce n'est pas une mesure d'impact du volume sur le prix. Pas de score de prochain symbole.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/impactcomma_h1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.impactcomma_h1 sortie`. Tests : invariance à l'échelle de volume, rupture, préfixes immuables, mutation après la coupe. Deux exécutions, 3,62 et 3,24 s, JSON et archives privées identiques octet pour octet. Réserve 2022–26 fermée, aucun ordre ni conclusion de rentabilité.