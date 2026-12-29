# Changement de structure des transitions de signes H+1

Préenregistré avant calcul ([protocole](PROTOCOL.md), commit 73e32ca20b87cee7122f7eb42fed469c458c2155). 16 SHA d'archives contrôlés, parité JS/Python 1 024 fixtures/2 048 préfixes et 352 différences DET/PERSIST. Deux sorties identiques, 16 évaluations.

| DEV | TRAIN | N | LAST | COUNT8 | DET | PERSIST | MARG | TV | JOINT | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 8721 | 1425 | 54,965 % | 55,033 % | 54,965 % | 54,965 % | 54,965 % | 54,965 % | 54,965 % | 54,965 % |
| 2019NovDec | 8721 | 1425 | 56,995 % | 56,852 % | 56,995 % | 56,995 % | 56,995 % | 56,995 % | 56,995 % | 56,995 % |

## Conclusions

- Les six bras enrichis DET/PERSIST/MARG/TV/JOINT/LAG reproduisent exactement les décisions LAST sur les deux fenêtres (2 850 origines), bien que DET diffère de PERSIST sur 160/125 origines, MARG 799/729, LAG 264/283. Toutes les cellules nominales sont couvertes, aucune origines DEV inconnue. Ce n'est pas une absence de tokens.
- COUNT8 change seulement une décision favorable sur le premier bloc, deux défavorables sur le second. L'effet reproduit ce qui est déjà visible sur le support 38 heures, pas une découverte attribuable aux transitions.
- La grammaire de la variation de déterminant, malgré sa structure mathématique distincte et une échelle indépendante, n'apporte aucune correction horaire. NLL est disponible dans les agrégats, mais n'établit pas de gain directionnel. Pas de transport ni de 60 % confirmé ; réserve 2022–26 fermée.

[Code](run.py) · [Agrégats](metrics.json), sans cours ou sorties par cas.
