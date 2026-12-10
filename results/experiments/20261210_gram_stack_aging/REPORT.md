# GRAM — séparer le temps d'attente par famille de mouvement

L'aire sous la profondeur vaut exactement la somme des temps passés sur la pile par tous les signes finalement annulés. Chaque signe contribue une unité à la profondeur entre son empilement et son annulation. On peut donc répartir ce temps entre les deux familles de symboles au lieu de ne conserver que le total.

Les mots `[2,2,1,−1,−2,−2]` et `[2,1,2,−2,−1,−2]` ferment à six lettres, même histogramme, profondeur maximale 3 et aire 9. Pourtant les deux familles accumulent respectivement **1 et 8** unités de temps contre **3 et 6**. L'écart absolu change même si l'on n'attache aucune signification aux noms des familles.

Sur 390 625 mots et 5 220 préfixes fermés distincts, fixer durée, histogramme, profondeur et aire produit 214 groupes. La différence signée des temps distingue encore **98 groupes** ; la différence absolue, **79**. Le contrôle de terrain pertinent est donc l'aire totale à frontière identique, en comparaison à l'aire par famille et à une permutation des familles sur les mêmes horloges. Pas de score de marché ; deux exécutions identiques.
