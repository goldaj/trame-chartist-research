# J+1 · Dialectes partagés : résultats exploratoires

[Protocole avant calcul](PROTOCOL.md), 27 décembre 2026. **Aucune promotion.** 698 dates TRAIN (2018–19), 731 dates MONITOR (2020–21), 4 actifs et 5 bras par actif = 20 ajustements. 16 fichiers natifs Bitstamp vérifiés, 3 lignes LTC hors année retirées, aucune date supplémentaire exclue pour volume. Aucune réserve 2022–26. Les cibles sont corrélées ; 4 actifs ≠ 4 réplications indépendantes.

| Actif | NATIVE | POOL | EX | MATCH | MIX |
|---|---:|---:|---:|---:|---:|
| BTC | 51.561 % | 56.915 % | 56.915 % | 51.902 % | 56.915 % |
| ETH | 54.027 % | 54.841 % | 54.841 % | 54.399 % | 54.027 % |
| XRP | 56.075 % | 57.260 % | 56.592 % | 51.152 % | 57.260 % |
| LTC | 53.507 % | 53.303 % | 52.071 % | 52.620 % | 53.303 % |

| Actif | Bras | Δ BA vs NATIVE (pp) | Borne 5 % (pp) | Réparations | Dégradations | BA 2020 | BA 2021 |
|---|---|---:|---:|---:|---:|---:|---:|
| BTC | POOL | 5.354 | 2.794 | 104 | 77 | 59.066 % | 55.056 % |
| BTC | EX | 5.354 | 2.794 | 104 | 77 | 59.066 % | 55.056 % |
| BTC | MATCH | 0.341 | -1.909 | 60 | 69 | 52.371 % | 51.984 % |
| BTC | MIX | 5.354 | 2.794 | 104 | 77 | 59.066 % | 55.056 % |
| ETH | POOL | 0.814 | -0.753 | 34 | 35 | 55.712 % | 53.966 % |
| ETH | EX | 0.814 | -0.753 | 34 | 35 | 55.712 % | 53.966 % |
| ETH | MATCH | 0.372 | -3.438 | 155 | 156 | 56.545 % | 52.242 % |
| ETH | MIX | 0.000 | 0.000 | 0 | 0 | 56.251 % | 51.793 % |
| XRP | POOL | 1.185 | -0.632 | 36 | 24 | 58.473 % | 56.029 % |
| XRP | EX | 0.517 | -1.865 | 70 | 59 | 57.800 % | 55.393 % |
| XRP | MATCH | -4.923 | -7.286 | 75 | 101 | 51.925 % | 50.446 % |
| XRP | MIX | 1.185 | -0.632 | 36 | 24 | 58.473 % | 56.029 % |
| LTC | POOL | -0.204 | -3.723 | 136 | 139 | 54.847 % | 51.765 % |
| LTC | EX | -1.437 | -5.367 | 169 | 177 | 52.583 % | 51.523 % |
| LTC | MATCH | -0.888 | -3.465 | 75 | 79 | 55.059 % | 50.128 % |
| LTC | MIX | -0.204 | -3.723 | 136 | 139 | 54.847 % | 51.765 % |

**Observation** : sur BTC, POOL, EX et MIX donnent 56,915 %, +5,354 pp face à NATIVE (borne descriptive appariée +2,794 pp ; 104 réparations, 77 dégradations). EX n'a aucun BTC dans l'ajustement des comptes, mais ses exemples supplémentaires sont vus aux mêmes dates que BTC ; l'état BTC utilise ses propres 30 observations historiques. Les trois décisions ne constituent pas trois réplications : les résultats sont identiques, et MATCH à nombre d'exemples égal ne confirme pas le gain. L'effet est plus faible sur ETH/XRP et défavorable sur LTC. Meilleur absolu XRP POOL 57,260 %, BTC EX 56,915 % sous 60 %. TWIN 56,317 % n'est qu'un repère historique non apparié. MONITOR est déjà exploré ; pas de sélection finale, pas de réutilisation pour modifier les seuils. Tester sur une période distincte et distinguer l'effet du nombre d'observations de celui de l'actif, avant toute promotion.

Reproduction : `python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21 > metrics.json` (dossiers des fichiers JSON nommés année ; contrôles dans le script). Fixtures PASS, deux exécutions identiques octet par octet. SHA256 des métriques : `6b37e59afd0930bb5e166b8635f0be511493401b65d0d63c4d0d1870a0b5fb78`. Voir [agrégats](metrics.json) et [runner](run.py). Aucun poids, prix brut ou prédiction individuelle publié.
