# H1-657 ACCENTSYNC — prix et volume avec une file d’attente

Apparier un mouvement de prix à un bond de volume au plus trois heures plus tôt ou plus tard donne **55,624 %** si la priorité est au plus ancien événement disponible, contre **55,615 %** au plus récent, 55,602 % pour l’appariement simultané seul, 55,600 % pour les marges et **55,714 % CUT**. Face au plus récent, l’écart +0,009 point a un IC mensuel de [−0,066 ; +0,082] ; face à CUT, −0,091 point [−0,223 ; +0,038]. Pas de gain établi.

Sur 43 056 fenêtres ajustées, 40 913 ont une paire avec la priorité ancienne ; les règles produisent une représentation différente dans 15 125 fenêtres, un nombre de paires différent dans 1 724 et 284 décisions de direction différentes. On compare donc deux grammaires réellement distinctes sans changer les événements disponibles. Le signe du délai n’implique aucune causalité prix–volume. Deux replays exacts, motifs ouverts et priorité immuables par préfixe, aucune réserve.

[Protocole](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/accentsync_h1.py). Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/accentsync_h1.py exotic657/a`.
