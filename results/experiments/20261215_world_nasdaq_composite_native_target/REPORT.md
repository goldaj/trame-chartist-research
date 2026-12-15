# WORLD · Nasdaq Composite : davantage d'historique ne donne pas une meilleure direction

Le [fichier EOD du fournisseur](https://indexes.nasdaq.com/Index/History/COMP) contient 4 539 dates sur 2004–21, dont **9 lignes de niveau zéro** éliminées comme non-prix avant tout rendement. Reste **4 530 clôtures**, du 2 janvier 2004 au 31 décembre 2021. Pas d'interpolation, ni d'usage intrajournalier : [la dénomination FRED](https://fred.stlouisfed.org/series/NASDAQCOM) confirme qu'il s'agit de valeurs à la clôture du Nasdaq, pas d'un ETF ou du Nasdaq-100.

| Train | Taille | Retours seuls 2019–21 | Boucle stricte | Boucle libre |
|---|---:|---:|---:|---:|
| Long 2004–18 | 3 762 | 47,879 % | 49,768 % | 49,374 % |
| Récent 2014–18 | 1 257 | 50,589 % | 49,631 % | 47,019 % |
| Ancien, même taille | 1 257 | 47,964 % | 48,218 % | 50,126 % |

Sur 756 séances identiques, la boucle stricte du train long améliore son modèle simple de 1,889 point (IC95 mensuel +0,141 à +3,765), mais **reste sous 50 % et sous le modèle simple du train récent**. La boucle libre du train ancien atteint 53,459 % sur les seules 251 séances 2021, mais 50,126 % sur l'ensemble 2019–21 et 47,019 % avec l'apprentissage récent de même taille ; aucune robustesse entre réglages déjà fixés. Aucune valeur de cours ou sortie par séance publiée (données Nasdaq), ni ouverture de réserve. Le décodeur est celui de [l’expérience or](../20261215_world_gld_epoch_pool/check.py), pas un nouveau modèle choisi après lecture.
