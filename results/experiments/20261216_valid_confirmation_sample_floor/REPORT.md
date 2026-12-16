# VALID · Pourquoi un petit lot ne peut pas confirmer une performance proche de 60 %

Repère calculé exactement pour un test **fictif et indépendant**, avec mêmes nombres de vraies hausses et de vraies baisses et même taux de réussite dans les deux classes. Le test unilatéral à 5 % demande que le score observé dépasse assez 60 % pour écarter une fluctuation ordinaire.

| Taille de lot illustrative | Bonnes réponses minimales | Score observé requis | Chances de confirmer si la vraie performance est 62 % | Si elle est 65 % |
|---|---:|---:|---:|---:|
| 56 | 41 | 73,21 % | 5,33 % | 12,42 % |
| 274 | 179 | 65,33 % | 14,15 % | 48,23 % |
| 365 | 235 | 64,38 % | 18,85 % | 62,05 % |
| 1 367 | 851 | 62,25 % | 43,54 % | 98,41 % |

Sur la grille de tailles par pas de 20, pour atteindre **80 % de chances** dans ce même scénario, il faut environ **14 860** observations indépendantes à 61 % réels, **3 740** à 62 %, **620** à 65 %, ou **160** à 70 %. La première taille qui passe peut varier légèrement par la discrétisation des bonnes réponses. Si la vraie performance est exactement 60 %, la chance de franchir le test reste au plus de 5 % : accumuler des observations ne crée pas une marge au-dessus du seuil.

Ce tableau ne s’applique pas directement à des heures de BTC chevauchantes ni à des jours corrélés. Les lignes impaires ne sont que des illustrations binomiales. Une validation réelle doit figer le modèle, le protocole et la cohorte indépendante, utiliser la précision équilibrée réelle et tenir compte des blocs temporels ; utiliser des modèles ou seuils choisis d’après ce lot invaliderait le tableau. La bonne conséquence : demander au candidat d’offrir une marge crédible face aux repères **avant** de dépenser une cohorte de confirmation. Aucune donnée ni réserve ouverte.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Seuils et puissances](results.json).
