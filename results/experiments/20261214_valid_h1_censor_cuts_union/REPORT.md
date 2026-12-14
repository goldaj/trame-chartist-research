# VALID · Élargir la coupe de fin d’heure rend d’autres corrections possibles, pas encore prévisibles

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

Sur **43 800 origines** appariées, CENSOR coupe une, cinq ou quinze minutes de la construction, sans modifier la cible. Les trois restent des variantes d’une seule famille. Le plafond rétrospectif de leurs désaccords combinés monte à **73,662 %** contre **72,672 %** pour les rotations conjointes (0/4 096 aussi haut). Seules, les coupes donnent **62,561 / 66,995 / 70,266 %** avec les réponses. Les coupes min1 et min15 ajoutent **2 918 réparations accessibles hors min5** (+6,667 points contre +6,414 pour le témoin médian ; 0,10 % des tirages atteignent l’incrément). Le Jaccard min5/min15 est 51,95 % sur décisions divergentes.

Sur 2021, l’oracle combiné atteint 70,655 % contre témoin médian 69,943 %. Mais en causal **la majorité ne fait que 54,501 %** sur toutes les dates, contre 54,340 % min5 seul et **55,714 % CUT**. Plus de fenêtres de possibilités ne fait pas une prévision plus précise. Le gain rétrospectif ne légitime ni le choix automatique de min15, ni un optimum de seuil, ni des votes multiplés comme preuves indépendantes. Les tests de rang M1 précédents restent négatifs ; chercher une autre information ou une architecture différente, pas un vote à plus de coupes.

Rejouer : `python check.py CUT54.npz CENSOR115.npz` (empreintes dans le code). Aucun cours ni prévision unitaire publiée, réserve fermée.