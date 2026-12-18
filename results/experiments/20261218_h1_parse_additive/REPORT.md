# TRAME H+1 : ajouter le retour à l’accord à CUT

**Le complément est négatif dans les deux années.** L’expérience [sans CUT](../20261218_h1_parse_rejoin/REPORT.md) comparait des décodeurs autonomes ; ici on conserve le score CUT en offset et on ne forme qu’une correction régularisée à partir des 26 277 exemples TRAIN. Mêmes 17 520 heures 2020/21, seuil et labels. Données disponibles au plus tard à l’origine, réserve 2022–2026 fermée.

| Variante | 2020 | 2021 | Pool |
|---|---:|---:|---:|
| CUT | 56,83 % | 53,81 % | **55,31 %** |
| CUT + statique | 56,32 % | 53,10 % | 54,70 % |
| CUT + statique + reconvergence réelle | 56,16 % | 53,24 % | 54,69 % |
| CUT + statique + reconvergence décalée | 56,39 % | 52,94 % | 54,65 % |

Dynamique réelle : **413 corrections, 531 erreurs introduites** face à CUT, soit −0,618 point, intervalle bootstrap par jours à 95 % **[−0,947 ; −0,288]**. Face à CUT + statique, elle change 267 décisions (132 corrections, 135 erreurs) et l’écart est de −0,009 point, intervalle **[−0,195 ; +0,185]**. Le léger avantage autonome de la reconvergence sur le statique n’est donc pas reproductible comme complément à CUT sur le même lot. **Arrêt de cette piste H+1**, pas de réglage supplémentaire sur 2020/21.

[Protocole avant entraînement](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). Exécution dot cloud, un processus CPU : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <racine-des-années-minute> <banque-CUT-gelée>`. Aucune série privée ni prédiction individuelle publiée.
