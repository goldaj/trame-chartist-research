# VALID · La purge à l’heure de décision peut supprimer toutes les avances certaines

Sur 240 100 paires où les deux barrières sont touchées dans les six pas, les 9 retards possibles donnent **2 160 900** cas pondérés. **1 643 524** sont réellement parvenus à l'origine six sous le modèle à retards indépendants ; **1 668 972** sous retard commun. L'accord reste à 50 % sur cette fixture symétrique, mais dans la population visible seulement 233 928 cas ont une avance garantie sous les retards indépendants, contre 491 832 sans heure de publication.

Si on exige que toute réception possible précède ou atteigne le pas 6 sans élargir le regard en arrière, la purge robuste conserve **1 166 400 cas et zéro avance certaine** : le premier passage le plus tôt est au pas 2, le dernier admissible est 4, et l'avance stricte demande plus de 2 pas. Le couple (2,5) est strictement ordonné, mais n'arrive à temps que dans 6 des 9 scénarios. Pour tester cette grammaire au marché, placer **toute** la fenêtre avant la marge de réception au lieu d’en amputer les derniers pas. Un délai de deux pas reste une hypothèse de stress, pas une mesure.

`python run.py` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).
