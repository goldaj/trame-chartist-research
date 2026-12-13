# GRAM · Un témoin trop apparié peut ne plus modifier ce qu’il doit tester

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). **6 561 mots ternaires de huit lettres**. Les trois contrôles gardent les extrémités, puis ajoutent successivement histogramme, paires dirigées et triplets. Les partitions sont bien imbriquées ; journaux de préfixe vérifiés pour le parseur adaptatif.

| Le témoin préserve… | Mots sans alternative | Alternatives par mot, soi inclus (moyenne) | Mots où les boucles peuvent changer | Suffixe terminal | Frontières adaptatives |
|---|---:|---:|---:|---:|---:|
| Lettres | 27 | 48,24 | 6 498 | 5 976 | 5 208 |
| Lettres et paires | 345 | 6,64 | 1 548 | 3 492 | 2 896 |
| Lettres, paires et triplets | 5 133 | 1,25 | **12** | 288 | 466 |

Apparier les triplets laisse **78,2 %** des mots sans aucune alternative, et peut changer la signature des boucles pour **0,18 %** du corpus seulement. Même avec une alternative, la propriété ciblée peut rester inchangée. À l’inverse, se contenter des marges produit beaucoup de variation, mais ne tient pas l’activité constante. **Décision :** publier deux couvertures distinctes avant de lire un contraste réel/témoin (mot changeable et propriété effectivement changeable), sans considérer un témoin inerte comme preuve contre la grammaire. Ce sont des comptes exhaustifs synthétiques, pas une estimation de la couverture BTC.
