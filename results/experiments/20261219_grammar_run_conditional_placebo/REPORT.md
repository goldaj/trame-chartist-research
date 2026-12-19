# Mélanger l’ordre sans modifier la bougie ni les effectifs

[Protocole](PROTOCOL.md) · [Code](replay.js). Deux sorties identiques de `node replay.js`. Le comptage par état et la reconstruction par rang retrouvent chacun des **6 561 chemins**, dans les mêmes **171 groupes** que l’énumération brute, sans oubli ni répétition. Les **25 groupes à chemin unique** ne permettent aucun mélange.

Donner un rang uniforme entre 0 et le nombre de variantes moins un donne un chemin uniforme dans son groupe. Cela conserve exactement les quatre valeurs de la bougie et les trois effectifs de signes, contrairement à un mélange arbitraire. Le test ne tire pas de rang aléatoire : il contrôle toute la correspondance. Pour un futur témoin sur données de marché, vérifier aussi la part de cas où le rythme varie effectivement et rapporter séparément les cas sans liberté. La faisabilité n’est établie ici que pour des pas unitaires discrets de longueur 8. Aucun score de prévision, aucun accès à la réserve.
