# Alignement du mot horaire sur celui de la veille

[Protocole préalable](PROTOCOL.md), commit `273f76cd267c5c7f628426c42b25e1ddf42cd216`. 8 fits (8 têtes sur 2018), 16 évaluations, 8 726 origines TRAIN et deux fenêtres de 1 430 TEST. Minimum t−33 à t+1, 34 intervalles continus incluant la cible ; aucune traversée d'octobre. 65 536 couples synthétiques, 37 792 où renverser le mot ancien change le nombre de correspondances ; identité et complément et permutation commune vérifiés.

| TEST | LAST | BAG | H24 | H23 | H25 | H24-REV | PRIOR24 | HOUR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 55,122 % | 51,536 % | 54,988 % | 55,302 % | 55,049 % | 55,122 % | 54,695 % | 54,935 % |
| 2019NovDec | 56,861 % | 54,502 % | 57,003 % | 55,232 % | 56,860 % | 56,861 % | 57,029 % | 56,261 % |

**Alignement quotidien non transporté.** H24 ne change que deux choix dans chaque fenêtre par rapport à LAST : deux dégradations (août/sept) puis deux réparations (nov/déc). Bornes descriptives −0,336 et 0 point. Les symboles H24 et H23 diffèrent sur 1 178/1 212 origines, H24 et H25 sur 1 177/1 208, H24 et REV sur 856/881, mais le décodage reste presque toujours celui de LAST. REV est exactement LAST sur les deux fenêtres. H24 n'améliore pas le log-loss équilibré, ni la borne face aux trois témoins dans les deux fenêtres. Le petit avantage nominal de PRIOR24 sur novembre/décembre ne se retrouve pas en août/septembre. Aucun candidat.

Le test n'isole pas une causalité de saisonnalité UTC ; il montre que le symbole présente des différences abondantes sans nouveaux choix utiles. Cible BTC/USD inchangée, CUT gelé non apparié, réutilisation exploratoire des dates et pas confirmation indépendante. Aucune réserve ni ordre, pas de prix, de poids ou de cas individuels publiés.

[Code](run.py), [agrégats](metrics.json), deux sorties identiques SHA-256 `f65c5a387858b458aa547acaa025465389be1c40281ced7c4b4d8ed29c14e184`. Exécuter avec les quatre répertoires natifs 2018 S1, T3, T4 et 2019 mois choisis ; empreintes vérifiées par le code. Aucune promotion.
