# H1-921 · MEDIANESCAPE
La médiane d’un mélange corps/mèche bougie par bougie peut sortir de l’intervalle entre les deux médianes séparées. Fermer au premier tel écart d’au moins un dixième de la plage normalisée rend la grammaire sensible à l’appariement réel. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/medianescape_h1_921.py) · [Agrégats](metrics.json).

Sur **43 800 origines**, **27 953** fermetures M1 (63,82 %) à 8 minutes en médiane, contre **17 314** (39,53 %) quand la mèche est retardée d’une bougie. Le témoin à moyenne arithmétique ne ferme jamais comme prévu : la moyenne de la moyenne reste entre les moyennes marginales.
- M1 TRAIN long : **55,674 %** ; court : **55,717 %** ; **55,714 % CUT**. Écart long/CUT −0,040 point (IC mois [−0,105 ; +0,025]).
- Témoins longs : mèche retardée **55,648 %** et lecture fixe **55,707 %**. La différence vrai/retardé n’est pas établie sur la cible (IC [−0,067 ; +0,120] point), malgré un écart de fermeture de plus de 24 points.
- M5 longue **55,714 %** ; sur les 3 998 heures où M1 et M5 ferment, respectivement **56,010 %** et **56,178 %**, contre **56,131 % CUT**. L’échelle M5 dispose d’un seul instant de clôture possible après la fenêtre d’alignement, contrairement à M1 ; ce n’est donc pas une isolation pure de la résolution.

La syntaxe change ce que la grammaire détecte, sans établir de gain de direction. Les témoins synthétiques vérifient l’impossibilité linéaire et l’absence de révision du préfixe. Deux replays CPU agrégés et privés identiques ; aucun fichier individuel publié, réserve 2022–26 fermée.
