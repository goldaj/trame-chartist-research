# Codec de précédence : le premier contact ne fixe pas toujours l’ordre

[Protocole](PROTOCOL.md) · [Code](check.py). Deux exécutions identiques sur les 4 096 chaînes synthétiques, soit 32 768 couples chaîne+masque et 65 536 comparaisons de préfixe. Zéro issue vraie éliminée, zéro incohérence avec le témoin projeté, zéro dépendance au suffixe dans la fixture. La sortie de préfixe n’utilise jamais le parent.

| Type de masque | Cas | Premier contact fixé, ordre riche encore ambigu sans parent | Ensemble riche réduit par parent | Ensemble « premier contact » réduit par parent |
| --- | ---: | ---: | ---: | ---: |
| Deux pas voisins | 20 480 | 1 568 | 2 480 | 288 |
| Deux pas séparés de trois unités | 12 288 | 640 | 1 488 | 248 |
| **Total** | **32 768** | **2 208** | **3 968** | **536** |

Une fois le vrai parent fourni, aucun cas du type « premier contact fixé, ordre riche ambigu » n’est resté dans cette fixture. Il reste toutefois 10 368 sorties riches ambiguës après parent. Ne pas comparer directement les nombres absolus d’ensembles ambigus entre alphabets : l’état « contacts dans le même pas » est une seule catégorie riche, mais sa projection contient deux premiers sens possibles parce que l’ordre sous le pas est inconnu.

La fixture montre une différence descriptive de contenu, pas un gain prédictif ni un taux de marché. Un éventuel pilote doit comparer la sortie riche, sa projection et un témoin ayant les mêmes entrées, la même durée et les mêmes masques. Aucun prix, modèle ou accès à la réserve.
