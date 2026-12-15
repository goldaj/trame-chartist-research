# VALID · Quel discernement manque au sélecteur pour passer à 60 % ?

Sur **17 519 heures**, CUT fait 55,31 % et les trois variantes courtes s'en écartent sur 7 105 heures. L'arbitre doit distinguer les bonnes et les mauvaises bascules. Dans le **scénario théorique qui demande le moins d'information** pour atteindre 60 %, il capterait **54,3 % des corrections possibles** et déclencherait **26,1 % des dégradations possibles**, soit 64,7 % de corrections parmi les bascules en poids équilibrés. Une stratégie parfaite sur ses seuls déclenchements pourrait au contraire ne capter que 24,7 % des corrections, sans aucune dégradation. Ce sont deux points sur le même compromis, pas des stratégies apprises.

| Lot | CUT | Information minimale par heure | Corrections captées / dégradations déclenchées au minimum |
|---|---:|---:|---:|
| 2020 | 56,82 % | 0,0146 bit | 43,6 % / 23,0 % |
| 2021 | 53,81 % | 0,0367 bit | 62,5 % / 27,1 % |
| 2020–21 | 55,31 % | 0,0246 bit | 54,3 % / 26,1 % |

Sur les désaccords seuls, le plancher pondéré est 0,0606 bit. **Ce petit nombre n'est pas une quantité de données à télécharger, ni une précision réalisable.** Il mesure l'information statistique que la décision doit contenir sur le succès de la bascule avec les poids de la précision équilibrée. Une barrière sans erreur exige un plancher plus élevé dans ce lot (0,0564 bit par heure) même si elle bascule beaucoup moins souvent. Tous les nombres portent sur ce menu et ces dates, pas sur l'oracle complet.

Au gain fixé, le problème est convexe : une politique dépassant le gain peut être amincie au hasard vers CUT, sans augmenter l'information sur la réponse. On minimise donc sur la droite du gain requis. L'optimum numérique reproduit les fixtures (choix indépendant, choix parfait), et donne une valeur compatible avec le balai de 2 001 points. Pas de nouvel ajustement, de choix de rythme, ni de réserve. [Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques 58/60/62 %](metrics.json).