# D1-855 · CPIMOTOR : la composition de l’IPC n’améliore pas TWIN
Le modèle reçoit la dernière édition alors disponible, jamais le prochain chiffre ni le chiffre d’une édition révisée depuis. Le pilote compare les signaux sur **725 des 731 jours** de 2020–21, avec **25 éditions distinctes** représentées (y compris les dernières connues au début de la période). TRAIN : 1 027 jours et 34 éditions. Les répétitions quotidiennes d’un communiqué ne constituent pas autant d’événements indépendants.

| Variante | Précision équilibrée sur les mêmes 725 jours |
|---|---:|
| TWIN | 56,240 % |
| Âge seul | 55,200 % |
| Signe du titre et âge | 54,848 % |
| Titre, âge et leader courant (principal) | 55,226 % |
| Titre, âge et leader retardé d’une édition | 54,564 % |

Le leader courant fait mieux que le titre seul dans ce test, **+0,378 point**, mais l’intervalle mensuel apparié inclut zéro **[−0,127 ; +0,900]**. Il ne bat pas TWIN : **−1,014 point**, IC **[−2,825 ; +0,598]**. Brier 0,246445 contre 0,246354 pour TWIN. Aucun gain établi et aucune raison de remplacer le repère. Ce score TWIN sur le support réduit n’est pas le repère de 54,521 % pour toutes les origines. Il s’agit d’un champ supplémentaire, pas d’une nouvelle règle de segmentation.

Les quatre rééditions suivent l’[audit WORLD](../20261210_world_cpi_complete/REPORT.md), avec horloge conservatrice. Protocole [prépublié](https://github.com/goldaj/trame-chartist-research/commit/13c1ee2d53860a26d7b6bb0ff0efa9e7fd73eb40), deux calculs CPU identiques, aucune consultation de la réserve. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/cpimotor_d1_855.py) · [Agrégats](metrics.json). Rejouer depuis le dépôt préparé : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/cpimotor_d1_855.py chemin_des_quatre_archives out/cpimotor`.
