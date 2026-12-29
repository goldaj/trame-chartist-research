# A priori des états légaux · séries terminales J+1

[Préenregistrement](PREREGISTRATION.md) · [Code](run.js) · [Mesures](metrics.json)

**Aucun changement de décision.** 312/312 BA parent identiques, 48 nouveaux scores de contrôle, 60 106 fixtures dont l'énumération exhaustive des 32 768 mots de 15 signes, 116 préfixes causaux, deux reprises identiques 13900/13252 ms. 360 scores/rejeux comptabilisés. Réserve fermée.

| Code | Produit nominal | États réalisables | États impossibles |
|---|---:|---:|---:|
| RUN | 16 | 16 | 0 |
| TRANS | 16 | 16 | 0 |
| RUN-COUNT | 144 | 58 | 86 |
| RUN-TRANS | 128 | 58 | 70 |
| RUN-ROT | 16 | 16 | 0 |
| RUN-LAG7 | 16 | 16 | 0 |
| TRANS-LAG7 | 16 | 16 | 0 |
| RUN-CAP3 | 6 | 6 | 0 |

Deux grammaires ont un produit cartésien trop grand : RUN-COUNT, 58/144 états légaux ; RUN-TRANS, 58/128. Avec un prior de masse totale 4, leurs pseudo-comptes par état légal passent respectivement de 4/144 et 4/128 à 4/58. Les six autres alphabets sont exhaustifs et leurs estimateurs sont inchangés par construction. Sur 2 557 origines MONITOR, les deux corrections de prior réellement différentes ne changent aucune de leurs 5 114 décisions. Sur les huit bras, 0/20 456 décisions changent ; les huit signatures restent distinctes entre elles mais identiques à leur parent respectif.

L'égalité des décisions n'est pas une identité universelle de l'estimateur : si N0≠N1, l'augmentation du pseudo-compte peut modifier le signe de (c1+a)(N0+4)−(c0+a)(N1+4). Elle est observée ici pour les six fenêtres, et ne démontre ni égalité des probabilités ni des futurs votes. La correction est une meilleure définition du support, pas une amélioration prédictive dans ce contrôle. 6/48 bornes positives LAST héritées des parents ; 0/48 positives contre LAST et COUNT, zéro ≥60 %. Aucun candidat promu, aucun de ces bras ne doit être compté comme une nouvelle signature indépendante sur ce corpus.
