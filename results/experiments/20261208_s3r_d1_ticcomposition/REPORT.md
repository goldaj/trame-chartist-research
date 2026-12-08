# D1-599 TICCOMPOSITION : un afflux agrégé peut cacher des ventes d'actions et de Treasuries

Dans les quatre premières éditions vérifiées du Trésor US, on lit le mois nouvellement connu, pas la série historique actuelle. Toutes les valeurs sont en milliards USD, non désaisonnalisées : total TIC (ligne 30), achats étrangers nets de Treasuries bonds/notes de long terme (5) et d'actions américaines (8).

| Mois observé | Total | Treasuries | Actions US | Première origine D1 UTC retenue |
|---|---:|---:|---:|---|
| Juillet, [16 septembre](https://home.treasury.gov/news/press-releases/jy0360) | +126,0 | +10,4 | −28,9 | 18 septembre |
| Août, [18 octobre](https://home.treasury.gov/news/press-releases/jy0414) | +91,0 | +51,6 | +8,0 | 20 octobre |
| Septembre, [16 novembre](https://home.treasury.gov/news/press-releases/jy0489) | −26,8 | +8,9 | −12,7 | 18 novembre |
| Octobre, [15 décembre](https://home.treasury.gov/news/press-releases/jy0537) | +143,0 | −50,9 | −22,4 | 17 décembre |

Trois mois sur quatre présentent au moins une composante de signe opposé au total. En octobre, les deux postes indiquent des ventes nettes malgré l'entrée agrégée. Le résiduel arithmétique représente 151 % du flux total ; il mêle plusieurs autres composantes, ce n'est pas une seule mesure bancaire. À l'édition suivante, le total de juillet est révisé de **+38,1 Md$ (+30,2 %)**, tandis que les deux composantes ne changent pas à la précision publiée ; le total d'août évolue de +0,1 et celui de septembre de −0,5 Md$. On ne recherche pas la révision d'octobre dans 2022.

Le [calendrier archivé](https://home.treasury.gov/archives-of-tic-monthly-data-releases) donne les dates, pas un premier reçu historique. Les gates retenus suivent le jour de diffusion, jamais le mois observé. Les séries de garde de titres n'identifient pas nécessairement le propriétaire économique, comme le note le [communiqué d'octobre](https://home.treasury.gov/news/press-releases/jy0537). Le prochain test possible doit séparer flux total et composition avec des éditions antérieures ; quatre sorties mensuelles ne justifient pas un modèle.

[Protocole avant analyse](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/ticcomposition_d1.mjs). Le parseur lit les lignes numérotées et vérifie l'en-tête mensuel ; calcul rejoué deux fois sur les mêmes extraits. Aucun fit, prix, ordre ou accès aux réserves.
