# VALID · Erratum : l’aire de BOWFLIP n’est pas l’aire trapézoïdale

D1-859 a utilisé **A_k = 2ΣP_i − kP_k**, exactement comme écrit dans son protocole. Ce n’est pas le double de l’aire géométrique entre le chemin interpolé et sa corde : il faut encore retirer le terme terminal P_k. Par exemple pour trois pas tous +1, chemin et corde sont confondus : l’aire géométrique est nulle alors que A_3 vaut 3. Le score publié reste bien celui du codage A ; aucune performance n’est attribuée au codage avec trapèzes.

Pour les deux pas opposés d, −d, à niveau terminal P inchangé, la différence exacte est 2(P+d). Ce terme terminal empêche aussi de réduire la règle à un franchissement par ±1. L’audit a retrouvé **156 clôtures de longueur paire** sur les données du protocole.

| Comparaison des frontières sur 1 826 fenêtres | Nombre |
|---|---:|
| Même clôture (les deux ferment au même instant) | 125 |
| Seul le codage original ferme | 370 |
| Seule la version trapézoïdale ferme | 92 |
| Les deux ferment à des instants différents | 105 |
| Aucun ne ferme | 1 134 |

L’identité a été vérifiée sur **531 441** suites ternaires et toutes les fenêtres historiques de l’essai. Les écarts changent la grammaire : **ne pas** présenter le remplacement B=A−P comme une simplification exacte. Aucun label ni fit ; deux sorties identiques. Réserve fermée. Reproduction : `PYTHONPATH=. python research/trame_parallel/valid_bowflip_alias.py`.
