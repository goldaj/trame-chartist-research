# Dépendance des décisions : faux franchissement de 60 %

22 scénarios synthétiques **calculés exactement par loi binomiale**, pas de fit marché ni simulation de prix. Fixtures : masse 1, moyenne et variance, monotonie des probabilités cumulées, parité cas indépendants, exact ≤ 5 %, PASS. [Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json).

Avec des blocs indépendants de B observations entièrement corrélées, chaque résultat de bloc est Bernoulli(p). Les classes alternent, donc BA=K/m avec m=n/B, E=p, Var=p(1−p)/m. C'est un scénario extrême, pas une estimation de la dépendance réelle de TRAME. Le tableau compare un score ponctuel ≥60 %, une borne Wilson unilatérale95% naïve (n bougies), la même sur m blocs, et le rejet exact P(K'≥K|p=60%)≤5%. En dessous de 60 %, toute promotion serait erronée ; à p=60 %, le rejet strict est une erreur de type I. Les probabilités très petites sont exprimées comme fractions, non en %.

| n | B | m | p | BA ≥60 % | Wilson naïf | Wilson blocs | Exact |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 720 | 1 | 720 | 55.00000000000001 % | 0.380 % | 7.164e-6 | 7.164e-6 | 5.050e-6 |
| 720 | 1 | 720 | 60 % | 51.618 % | 5.048 % | 5.048 % | 4.299 % |
| 720 | 2 | 360 | 55.00000000000001 % | 3.149 % | 0.118 % | 0.017 % | 0.017 % |
| 720 | 2 | 360 | 60 % | 52.287 % | 12.909 % | 4.699 % | 4.699 % |
| 720 | 12 | 60 | 55.00000000000001 % | 25.925 % | 12.101 % | 0.608 % | 0.608 % |
| 720 | 12 | 60 | 60 % | 55.578 % | 34.927 % | 4.129 % | 4.129 % |
| 720 | 30 | 24 | 55.00000000000001 % | 29.913 % | 17.300 % | 1.272 % | 1.272 % |
| 720 | 30 | 24 | 60 % | 48.908 % | 32.792 % | 3.997 % | 3.997 % |
| 720 | 60 | 12 | 55.00000000000001 % | 30.443 % | 30.443 % | 4.214 % | 0.829 % |
| 720 | 60 | 12 | 60 % | 43.818 % | 43.818 % | 8.344 % | 1.959 % |
| 720 | 120 | 6 | 55.00000000000001 % | 44.152 % | 44.152 % | 2.768 % | 2.768 % |
| 720 | 120 | 6 | 60 % | 54.432 % | 54.432 % | 4.666 % | 4.666 % |
| 17520 | 1 | 17520 | 55.00000000000001 % | 5.792e-41 | 4.072e-51 | 4.072e-51 | 3.231e-51 |
| 17520 | 1 | 17520 | 60 % | 50.328 % | 5.016 % | 5.016 % | 4.859 % |
| 17520 | 2 | 8760 | 55.00000000000001 % | 1.947e-21 | 1.383e-26 | 7.438e-29 | 7.438e-29 |
| 17520 | 2 | 8760 | 60 % | 50.464 % | 12.159 % | 4.969 % | 4.969 % |
| 17520 | 24 | 730 | 55.00000000000001 % | 0.359 % | 0.109 % | 6.926e-6 | 4.891e-6 |
| 17520 | 24 | 730 | 60 % | 51.607 % | 36.779 % | 5.168 % | 4.409 % |
| 17520 | 120 | 146 | 55.00000000000001 % | 11.521 % | 8.578 % | 0.190 % | 0.190 % |
| 17520 | 120 | 146 | 60 % | 50.899 % | 44.179 % | 4.602 % | 4.602 % |
| 17520 | 240 | 73 | 55.00000000000001 % | 21.586 % | 15.301 % | 0.676 % | 0.331 % |
| 17520 | 240 | 73 | 60 % | 53.171 % | 43.674 % | 5.296 % | 3.108 % |

**Ce qui change :**
- Avec 720 jours indépendants et une vraie BA55 %, chance ponctuelle de franchir 60 % = 0,380 %. Avec 24 blocs de 30 jours entièrement dépendants, elle monte à 29,913 %. La borne naïve prétend franchir l'objectif 17,300 % des cas, contre 1,272 % avec le test exact adapté.
- Avec 17 520 heures et blocs de 24 h, il ne reste que 730 tirages indépendants. À p=60 %, le taux de fausse promotion du Wilson naïf atteint 36,779 %, contre 4,409 % avec exact. 17 520 heures et blocs de 120 h, à vraie BA55 %, la chance brute de dépasser 60 % devient 11,521 %, la borne naïve 8,578 %, exact 0,190 %.
- Même si B est connu, Wilson blocs peut dévier à très petit effectif (m=12, p=60 %, 8,344 % de faux rejets ; exact 1,959 %). Méthode de test et support comptent tous deux.

Le chevauchement de tokens ne signifie pas que leurs erreurs sont entièrement corrélées. Beaucoup de fenêtres disjointes ne garantissent pas non plus indépendance. Les résultats imposent de conserver le compte de décisions effectives, examiner les dépendances des erreurs et des différences appariées, puis tester la sensibilité à plusieurs longueurs de blocs préenregistrées (pas choisir la meilleure après résultats). Sur un lot intact, une borne fiable est essentielle ; pas de retune de scores historiques. Aucun 60 % établi ici.
