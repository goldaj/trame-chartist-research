# VALID — Ajouter l’autre marché ne confirme pas de gain d’amplitude
Même panel de 452 origines TRAIN et 251/504 séances de test. L'ajout direct du tertile partenaire **dégrade le Brier de chacune des deux cibles dans les deux lots**. Le lissage vers le modèle natif réduit la dégradation (cohérent avec 19 à 22 états sur 27 ayant moins de 24 cas TRAIN), mais aucun ajout de partenaire contemporain ne bat le natif en Brier.

Sur S&P 500 en 2020–21, l'ajout lissé du GLD donne **31,75 % exact contre 30,16 %** natif, mais Brier **0,194319 contre 0,193279**. Le témoin à catégories désalignées fait **32,14 % exact et 0,192261**, donc explique mieux ce petit gain que le partenaire contemporain. Sur GLD, la fusion lissée obtient 29,76 % exact et Brier 0,211959, contre 30,75 % et 0,211800 du natif.

Ce test n'écarte pas un effet à d'autres horizons ou une relation différente entre actifs. Il écarte une règle simple d'enrichissement dans ce protocole et montre l'importance de contrôler la taille du vocabulaire. Aucun test de direction, valeur brute ni accès à la réserve.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Scores et supports](results.json).
