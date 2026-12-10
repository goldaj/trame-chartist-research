# WORLD — le premier couplage BTC/or ne passe pas ses témoins

On apprend un seul coefficient avant juillet 2021, qui redistribue la probabilité jointe sans changer aucune des distributions par actif. Les évaluations de juillet à décembre donnent :

| Horizon | Top 20 indépendant | BTC et or synchrones | Témoin appris avec or décalé |
|---|---:|---:|---:|
| H+1 | 926 / 4 416 | 929 / 4 416 | 929 / 4 416 |
| J+1 | 42 / 184 | 40 / 184 | 41 / 184 |

À H+1, les trois cas supplémentaires correspondent **exactement au même coefficient (+0,04)** que le témoin décalé ; aucune preuve que la simultanéité soit utile. À J+1, le couplage (+0,10) recule de deux cas. Aucun changement de top 1 aux deux horizons. La perte logarithmique du couple (bits, plus bas = meilleur) monte de 6,69876 à 6,69880 à H+1 et de 5,93225 à 5,93502 à J+1. Aucun gain directionnel mesuré. Les résultats quotidiens reposent sur seulement 89 jours d'ajustement, et la paire a été proposée après un diagnostic sur ce corpus : ce n'est pas une confirmation indépendante.

[Protocole avant entraînement](https://github.com/goldaj/trame-chartist-research/commit/f4322b423c580f38f03821d4f15024c1ff096813), contrôles de conservation des marges et deux exécutions identiques. Réserve fermée ; aucun résultat individuel publié. Code : `research/trame_parallel/world_pair_fit.py`.
