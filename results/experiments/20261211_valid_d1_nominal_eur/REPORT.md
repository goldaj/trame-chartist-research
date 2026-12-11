# VALID · Le routage nominal conserve un écart positif en EUR, non confirmé

Sur **731** dates communes de 2020–21, avec le même Ridge USD gelé et les mêmes cibles Bitstamp USD :

| Entrées nominales | Masque de fermeture | Précision équilibrée |
| --- | --- | ---: |
| TWIN | aucune correction | **56,317 %** |
| USD | USD | **57,748 %** |
| EUR natif | EUR | **57,144 %** |
| EUR natif | USD | **56,645 %** |
| USD | EUR | **57,395 %** |

Le transfert EUR complet obtient **+0,827 point** par rapport à TWIN (IC95 % par mois **[−0,338 ; +2,160]**, borne corrigée −0,558), **−0,604 point** descriptif contre USD. Le Brier EUR se dégrade légèrement face à TWIN (0,246599 contre 0,246579). Changer la devise sans le masque coûte relativement plus sur ce lot que changer le masque avec les champs USD, mais ce résultat ne démontre ni nouvelle causalité ni robustesse confirmée.

213 fermetures USD, 199 EUR, 156 communes ; 57 USD seules, 43 EUR seules, 7 communes mais à une longueur différente. Les prix EUR multipliés par deux changent zéro masque et zéro token nominal. Le modèle complet USD a reproduit **55,639 %** sur 1 826 jours ; les 348 entrées TRAIN n’ont pas changé. Les trois archives d’époque 2019–21 correspondent aux empreintes EUROVIEW ; aucun prix ou attribut par cas redistribué. 2019 sert seulement de contexte pour les premières dates évaluées.

Chronologie UTC et deux sorties identiques. Même plateforme ; entrée EUR D1 native vs USD agrégée H1 ; pas de nouvelle période, aucune validation indépendante ou promotion. Le transfert Binance précédent reste non scoré, et la réserve fermée. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/trame_parallel/valid_d1_nominal_eur.py).
