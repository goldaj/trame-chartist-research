# J+1 — L'union des règles simples contient déjà presque toutes les réponses

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](METRICS.json). Diagnostic oracle sur le support du gate causal antérieur : 30 évaluations de plafond (5 bras × 6 fenêtres), 16 fixtures, 116 préfixes, 2 rejeux identiques. Aucun fit supplémentaire ; candidats figés comme dans le lot parent.

| Fenêtre | LAST | Union LAST | Union COUNT | Union totale | Union des candidats admis par la porte | Min. sans un mois (porte) | Réparations (porte) | Part du gain porte requise |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 44,059 % | 87,535 % | 87,535 % | 73,541 % | 71,450 % | 107 | 54,071 % |
| 2016 | 46,932 % | 100,000 % | 81,960 % | 100,000 % | 75,833 % | 73,606 % | 102 | 45,215 % |
| 2017 | 53,403 % | 100,000 % | 80,296 % | 100,000 % | 60,898 % | 59,804 % | 26 | 88,018 % |
| 2018 | 55,632 % | 100,000 % | 89,385 % | 100,000 % | 57,555 % | 56,905 % | 7 | 227,073 % |
| 2019 | 48,995 % | 100,000 % | 97,458 % | 100,000 % | 73,691 % | 71,345 % | 90 | 44,562 % |
| 2020–21 | 57,362 % | 100,000 % | 97,864 % | 100,000 % | 59,093 % | 58,094 % | 13 | 152,382 % |

**Interprétation.** L'union LAST atteint 100 % à partir de 2016, parce que les décodeurs d'époque peuvent donner les deux réponses binaires opposées. C'est un témoin trivial de complémentarité et non un indice de prévisibilité. Le plafond de COUNT atteint aussi 97,864 % en 2020–21. Avec une porte qui exige un excès positif dans chacun des trois blocs passés, même un oracle connaissant la vraie réponse ne dépasse que 59,093 % (13 réparations, 302 erreurs restantes). Il faudrait 152,38 % du gain accessible pour atteindre 60 %. Son minimum en retirant un mois est 58,094 % et son maximum 59,878 %. La restriction causale actuelle est donc trop étroite sur cette fenêtre, indépendamment de la qualité du choix parmi les candidats admis. En 2017, le plafond 60,898 % tombe à 59,804 % en retirant un mois. Les 16 candidats récents, référence comprise produisent 10 signatures distinctes. Les plafonds ne sont pas des backtests de performances réalisables. Ne pas élargir le masque sur la base de cette fenêtre ; tester un critère nouveau sur futurs plis DEV. Pas de score promu, aucun accès réserve.
