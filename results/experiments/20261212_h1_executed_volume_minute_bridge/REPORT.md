# H1 · Transactions exécutées : les 1 440 minutes reconstruites concordent

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py) · [Fixtures](FIXTURES.md). Jour fixé : 15 novembre 2021 UTC, Binance **spot BTC/USDT**, distinct de la cible H+1 Bitstamp BTC/USD. Les trois dernières plages (17 095 724–18 144 299, 18 144 300–19 192 875 et 19 192 876–19 484 534 incluses) complètent les 19 484 535 octets. L’empreinte officielle du ZIP complet `5f13993f85d76c1c37b12898b4d77adae43842296a0e283ffc6cd78aa53b6455` et celle du ZIP de bougies épinglé ont été vérifiées avant lecture.

**Les 1 440 / 1 440 minutes concordent exactement** en OHLC, quantité BTC et nombre d’exécutions ; aucun trou d'identifiant. **499 085** paires d’exécutions successives partagent le même horodatage à la milliseconde. Pour chaque minute, discrétiser le log-prix en bandes de 10 pb depuis l’ouverture, puis agréger par quantité, pas par minute :

- **94,72 % des minutes (1 364/1 440)** contiennent plusieurs bandes.
- La bande du prix de clôture concentre **60,57 %** du volume observé ; lui attribuer les 100 % efface **39,43 %** qui s’exécutent ailleurs.
- Sur **52,29 % des minutes (753/1 440)**, le volume d’une toute première exécution dans une bande est ambigu si l’on ne dispose que du milliseconde. Pondérée par la quantité, la part des premières exécutions toutes bandes confondues va de **0,107 % à 1,015 %** selon l’ordre à égalité ; le paquet complet du premier milliseconde de rencontre pèse **3,162 %**. Ces quantités ne décrivent pas la même grammaire.

**Décision :** l’agrégation en bougies perd de l’information observable dans cette archive. Cela ne montre pas que l'information aide à prévoir H+1. Une seule journée, horodatage d’exécution, aucune mesure de réception. Prochain pas : contrôle causal de la fin de fenêtre, puis qualification de plusieurs journées présélectionnées. Comparer histogramme réel, séquence ID, paquet milliseconde et allocation à la clôture ; ne pas confondre l’ordre des IDs avec l’ordre de réception. Ni fit, ni score, ni réserve ouverte. Aucun prix ou cas individuel publié.
