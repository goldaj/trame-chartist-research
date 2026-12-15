# BTC J+1 : le passage de relais ETH/BTC ne bat pas le prix local

Le token ETH/BTC sépare les deux blocs de 12 h terminés à midi UTC. Leur direction s’inverse sur 100 jours du second semestre 2020 et 188 jours en 2021 dans le support commun. Le correcteur change **28 puis 25 décisions** par rapport au résumé normalisé, mais ne bat TWIN sur aucune des deux périodes.

| BA BTC/USD lendemain | 2020 S2, 184 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 55,903 % | 55,698 % |
| Résumé normalisé, à support TRAIN commun | 53,175 % | 52,889 % |
| Ratio ETH/BTC, total sur 24 h | 55,159 % | 53,197 % |
| Ratio ETH/BTC, passage de relais | 55,357 % | 54,280 % |
| Témoin ratio six heures plus tôt | 56,597 % | 54,266 % |
| Témoin BTC/USD de même dimension | 59,573 % | 54,347 % |

Mettre les approches à support égal limite ici le TRAIN à 157/341 jours ; ne pas juxtaposer ses scores au résumé entraîné depuis 2017. Le passage ETH/BTC dépasse le résumé de +1,39 point en 2021, mais l’IC mensuel apparié [−0,068 ; +2,797] traverse zéro, et le témoin BTC/USD fait un peu mieux. L’alignement réel n’améliore pas régulièrement la variante avancée de 6 h. Ni confirmation de réception à midi ni substitution de l’ETH/BTC à l’ETH/USDT.

Les 24 empreintes ZIP concordent. Le premier précontrôle détecte sept clôtures non horaires exactes ; elles restent des trous, sans déplacement d’horloge ni interpolation. Après exclusion du bord, **17 506** points admissibles, support 183/361 jours avec TWIN en repli pour les **1/4** autres. Le contrôle UTC et le cas synthétique de retournement sont vérifiés. Aucun accès à la réserve ou publication de cours. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py`.
