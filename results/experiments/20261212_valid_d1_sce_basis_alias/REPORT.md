# D1 : nominal + SCE et nominal + écarts contiennent la même information

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Même support **705 jours**, mêmes sources, seuil TWIN (56,431 %) et 24 éditions. Précontrôle D1 et SHA du script de source vérifiés.

| Deux variables de taux avec mêmes âges | Standardisation par colonne | Blanchiment covariance TRAIN |
|---|---:|---:|
| Nominal, SCE | 52,232 % | 52,669 % |
| Nominal, nominal − SCE | 51,796 % | 52,669 % |

Sous la standardisation marginale, **16 directions changent** entre les deux bases malgré une information identique. Sous blanchiment, **aucune direction ne change** et max |Δ probabilité| < 2×10⁻¹⁴. Les deux bases blanchies se déduisent par rotation ; L2 ne change pas sous cette rotation. Le rang est complet et le conditionnement reste dans le seuil admis, mais ces chiffres ne garantissent pas la stabilité sur n’importe quelle autre cohorte. La différence de performance entre les bases standardisées est un effet de l’encodage et de sa pénalisation, pas une nouvelle donnée.

L’écart seul rejoue 51,679 % et nominal + âges 54,252 % dans la version initiale ; blanchis, **51,679 % et 54,565 %**. Ajouter le SCE au nominal dans une base contrôlée ne bat pas le nominal seul ni TWIN. Ne pas compter les deux représentations inversibles comme deux nouveaux signaux, ni conclure à l’inutilité de toute mesure d’inflation. Rejeu CPU un fil : copier le `check.py` du pilote ex ante en `base.py` (SHA contrôlée). Réserve fermée.
