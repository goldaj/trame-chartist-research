# Multiplicité : sélection d'un menu corrélé et réplication indépendante

**Diagnostic synthétique, terminé. Pas de backtest marché.** Protocole initial et amendement publiés avant lecture des résultats, premier calcul interrompu sans résultat. La version conditionnelle binomiale termine en 1,615 s ; fixture exacte BA/accuracy et répétitions des six premières graines passent. Six scénarios × 24 répétitions × 3 menus imbriqués = 432 diagnostics de sélection ; 147 456 scores candidats TRAIN simulés (pas de modèles ajustés, pas de grammaires uniques).

Tous les candidats ont une probabilité correcte de 55 %. Le TEST indépendant n'est jamais utilisé pour sélectionner. Les classes alternent exactement, donc BA et accuracy coïncident.

| Origines | Partage | Corrélation paire empirique | Menu | Vainqueur TRAIN moyen | Vainqueur TEST moyen | TRAIN ≥60% | TEST ≥60% |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 732 | 0 | 0.0071 | 16 | 58.043 % | 54.850 % | 1/24 | 0/24 |
| 732 | 0 | 0.0071 | 128 | 59.876 % | 54.434 % | 10/24 | 0/24 |
| 732 | 0 | 0.0071 | 1024 | 61.066 % | 54.907 % | 24/24 | 0/24 |
| 732 | 0.75 | 0.5637 | 16 | 56.990 % | 55.795 % | 2/24 | 1/24 |
| 732 | 0.75 | 0.5637 | 128 | 58.123 % | 55.197 % | 3/24 | 0/24 |
| 732 | 0.75 | 0.5637 | 1024 | 58.931 % | 54.912 % | 4/24 | 0/24 |
| 732 | 0.95 | 0.9097 | 16 | 56.051 % | 54.685 % | 0/24 | 0/24 |
| 732 | 0.95 | 0.9097 | 128 | 56.415 % | 54.565 % | 0/24 | 0/24 |
| 732 | 0.95 | 0.9097 | 1024 | 56.944 % | 54.480 % | 0/24 | 0/24 |
| 17520 | 0 | -0.0010 | 16 | 55.639 % | 55.116 % | 0/24 | 0/24 |
| 17520 | 0 | -0.0010 | 128 | 55.982 % | 55.127 % | 0/24 | 0/24 |
| 17520 | 0 | -0.0010 | 1024 | 56.206 % | 55.024 % | 0/24 | 0/24 |
| 17520 | 0.75 | 0.5626 | 16 | 55.460 % | 55.007 % | 0/24 | 0/24 |
| 17520 | 0.75 | 0.5626 | 128 | 55.698 % | 55.058 % | 0/24 | 0/24 |
| 17520 | 0.75 | 0.5626 | 1024 | 55.883 % | 55.043 % | 0/24 | 0/24 |
| 17520 | 0.95 | 0.9022 | 16 | 55.339 % | 55.062 % | 0/24 | 0/24 |
| 17520 | 0.95 | 0.9022 | 128 | 55.408 % | 55.060 % | 0/24 | 0/24 |
| 17520 | 0.95 | 0.9022 | 1024 | 55.484 % | 55.094 % | 0/24 | 0/24 |

**Conclusion.** À 732 cas et 1024 candidats indépendants, 24/24 vainqueurs franchissent 60 % sur le jeu qui les choisit alors que 0/24 le font sur le jeu neuf ; moyenne 61,066 % versus 54,907 %. Avec corrélation théorique 0,5625, le taux de franchissement tombe à 4/24 ; avec 0,9025 à 0/24. À 17 520 cas, aucun des menus ne franchit 60 % sur aucun des scénarios simulés, mais la sélection reste optimiste. L'effectif temporel réel n'est pas forcément le nombre de bougies. 24 répétitions ne permettent pas d'estimer précisément des probabilités rares. Le résultat ne mesure ni la corrélation réelle des essais TRAME, ni leurs effets, et ne démontre pas qu'un score passé est un faux positif.

**Action scientifique.** Conserver l'ensemble des essais et non uniquement les meilleurs ; compter les signatures décisionnelles distinctes, quantifier leurs dépendances en TRAIN, garder une évaluation indépendante et distinguer l'optimisme de sélection d'une réelle amélioration causale. En particulier, 60 % ponctuels sur 731 jours réutilisés ne suffisent pas. Aucun retuning, pas de promotion, réserve intacte. [Protocole](PROTOCOL.md), [code optimisé](simulate_fast.js), [agrégats](metrics.json).
