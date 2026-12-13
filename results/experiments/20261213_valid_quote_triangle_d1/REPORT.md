# VALID · La conversion de devise explique les 36 divergences ETH

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Rejeu simultané sur les mêmes deux minuits de **132 cibles** du [panneau Binance](../20261213_d1_native_quote_transfer/REPORT.md), sans réparation de bougie et avec les mêmes empreintes et étiquettes.

Le rendement ETH/USDT moins BTC/USDT reproduit **36/36** divergences de signe entre ETH/USDT et ETH/BTC. Il en ajoute une où le rendement synthétique ETH/BTC vaut moins de 5 pb en amplitude (deux cas proches de zéro au total). En tout, le ratio synthétique et le natif s'accordent en signe sur **131/132** jours. Leur résidu absolu est de **1,35 pb** en médiane, **3,56 pb** au 95ᵉ percentile et **5,54 pb** au maximum.

**Conclusion.** Sur ce lot, les divergences principales sont liées au changement d'unité de compte, pas à une désynchronisation ou au résidu du triangle. Ne pas traiter ETH/BTC comme une seconde mesure du même objectif USD. Conserver les cotations natives : le cas limite montre que même la reconstruction simultanée ne doit pas remplacer l'étiquette officielle. Ce test utilise la clôture du lendemain pour expliquer le résultat, pas pour l'anticiper. Aucun fit ni score, aucune réserve ni donnée individuelle.
