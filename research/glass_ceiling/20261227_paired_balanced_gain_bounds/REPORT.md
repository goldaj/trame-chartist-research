# Bornes exactes de gain équilibré à partir de réparations agrégées

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/c6bccda1b3dc015a658e983c6ded684d463e9b6e/research/glass_ceiling/20261227_paired_balanced_gain_bounds/PROTOCOL.md). 288672 triplets synthétiques (étiquettes, témoin, candidat), 1639 agrégats distincts, n=2..6 ; bornes et extrêmes atteints tous vérifiés exactement en arithmétique entière, 628 ms. 56 agrégats ont bornes strictement de part et d'autre de zéro ; 44 agrégats à R>H ont néanmoins une allocation réalisable donnant gain BA négatif. Ce ne sont pas des taux de marché.

## Identité et preuve

Pour classe y, n_y=e_y+c_y, erreurs/corrects du témoin. Une réparation appartient aux erreurs initiales, un dommage aux bonnes réponses initiales. Donc R0 dans [max(0,R−e1), min(R,e0)] et H0 dans [max(0,H−c1), min(H,c0)]. Les contraintes sont suffisantes : choisir R0 parmi e0, R−R0 parmi e1, H0 parmi c0, H−H0 parmi c1, puis inverser ces décisions. Les quatre ensembles sont disjoints. 

\[
\Delta BA=\frac12\left(\frac{R-H}{n_1}+(R_0-H_0)\left(\frac1{n_0}-\frac1{n_1}\right)\right).
\]

Fonction affine en deux comptes ; les extrema exacts sont atteints aux coins du rectangle entier faisable. Si n0=n1, ΔBA=(R−H)/(n0+n1), identique à accuracy. Sinon, le signe peut varier selon allocation entre classes, même si R>H. Vérification avec numérateur entier (R0−H0)n1+(R−R0−H+H0)n0 et dénominateur 2n0n1. Les intervalles ne sont **pas** des intervalles de confiance ; ce sont bornes logiques d'identifiabilité d'un résultat agrégé.

| Exemple synthétique n0/n1 | R/H | gain accuracy pp | BA min pp | BA max pp |
|---|---:|---:|---:|---:|
| 500/500 | 66/60 | 0.600 | 0.600 | 0.600 |
| 300/700 | 66/60 | 0.600 | -5.286 | 6.714 |
| 100/900 | 10/9 | 0.100 | -3.944 | 4.500 |

## Implication TRAME

Quand un rapport indique seulement R/H (et éventuellement BA agrégée), il est incorrect d'en déduire une amélioration équilibrée des deux classes. Pour une nouvelle étude, enregistrer réparations et dommages **par classe** ainsi que n0/n1 et erreurs initiales, sans exporter les décisions par origine. Si un rapport ancien omet les classes, utiliser bornes conditionnelles uniquement quand les agrégats requis et provenance sont disponibles, sinon garder le constat qualitatif. Une hausse de BA pourrait aussi être concentrée dans une seule classe ; pour conclure à l'amélioration de chacune, vérifier les deux rappels séparément. Ne pas confondre bornes algébriques et incertitude statistique par blocs. Aucun prix, aucun fit marché, aucun score ou promotion.
