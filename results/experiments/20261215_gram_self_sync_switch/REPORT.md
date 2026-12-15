# GRAM — frontières variables, mêmes prévisions qu’avec bascule libre

Le flux est reconstruit exactement à partir du premier symbole, des longueurs de mots, de leur dernier pas contraire au mode et du suffixe inachevé. Le mode se déduit des huit pas déjà reconstruits : pas besoin d’une étiquette de mode transmise à chaque fermeture. Les 1 024 chemins des quatre scénarios passent le retour à l’identique et l’invariance des mots clos à une modification de la suite.

| Scénario | Frontière variable : bits/pas | Grille fixe 6 | Bascule libre à chaque pas | Mélange neutre |
|---|---:|---:|---:|---:|
| Régimes par 32 | **0,914** | 1,000 | **0,914** | 1,000 |
| Régimes par 2 | 1,322 | 1,322 | 1,322 | **1,000** |
| Répétition stationnaire | 0,734 | 0,733 | 0,734 | 1,000 |
| Pile ou face | 1,321 | 1,320 | 1,321 | **1,000** |

Le découpage variable évite en moyenne **333 frontières** par chemin de 512 pas dans le régime par 32 (179 mots clos, contre une possibilité de changer à chacun des 512 pas) **sans changer une prévision**. Ce n’est pas un avantage prédictif distinct : ajouter un pas conforme au mode ne peut pas renverser sa majorité glissante, même avec éviction d’un ancien pas. Un vrai basculement ne peut donc suivre qu’un pas contraire, et ce pas ferme déjà le mot. Le délai de détection est ailleurs : dans ce même scénario, 1,364 bit sur les huit premiers pas après une frontière de régime contre 0,765 ensuite. Le mode fixe qui correspond au régime stationnaire reste meilleur (0,720 bit).

Réduire le nombre de frontières sans coût prédictif est utile pour la représentation. Mais un modèle ne doit pas interpréter ce gain de découpage comme un signal BTC, ni confondre économie de frontières et encodage de fichier effectivement mesuré. Les résultats portent seulement sur ces séquences. [Protocole](PROTOCOL.md), [chiffres](metrics.json), `python check.py`.
