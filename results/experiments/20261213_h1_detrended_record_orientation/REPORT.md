# H+1 · Ordre des extrêmes sans pente, version minute

Sur **17 518 heures appariées**, **54,814 % contre 55,303 % CUT**, écart **−0,489 point**, IC [−0,792 ; −0,184] par semaines. **364** réparations, **449** dommages. Le candidat est sous CUT les deux années. Aucune hypothèse de prédiction validée à cette échelle, comme au [port quotidien](../20261213_d1_detrended_record_orientation/REPORT.md), sans prétendre qu’il s’agit d'une réplication indépendante.

| Bras sur mêmes heures | BA |
|---|---:|
| CUT | 55,303 % |
| Ordre après retrait de la pente | 54,814 % |
| Amplitude seule | 54,433 % |
| Rendement terminal / variation | 55,148 % |
| Ordre sur niveaux bruts, même amplitude | 55,373 % |

Le contenu complexe aide face à l'amplitude seule sans la battre de manière nette (IC du contraste [−0,218 ; +0,999]). Il fait moins bien que l'ordre brut (−0,559 point, IC [−0,899 ; −0,213]). L’ordre brut seul affiche **+0,070** point contre CUT, compatible avec zéro, pas un candidat retenu. Le Brier calculé sur le score relatif au seuil baisse un peu pour la forme détrendée alors que sa direction se dégrade.

2017 TRAIN, 2020/21 MONITOR, deux origines absentes de la cohorte commune par rapport aux 17 520 heures de CUT. Une journée de transition dans l'archive horaire reste exclue de tous les bras ; les minutes sont jointes par disponibilité de clôture et aucune heure cible n'entre dans le token. Empreintes, fenêtre et fixtures contrôlées ; deux sorties identiques. `OPENBLAS_NUM_THREADS=1 python run.py dossier_minute archive_cut.npz` (NumPy). Réserve fermée. [Protocole](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json).