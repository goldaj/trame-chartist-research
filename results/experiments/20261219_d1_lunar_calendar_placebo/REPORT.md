# J+1 : la phase lunaire approximative ne bat ni le témoin natif ni les placebos

**1 084 jours d'ajustement 2017–2019, 731 jours évalués 2020/21**, mêmes labels BTC/USD que TWIN et même information pour chaque modèle. Seule la colonne d'horloge diffère ; le modèle natif contient déjà le jour de semaine. Les prix de ses variables sont au minimum retardés d'un jour. La phase est un cosinus arithmétique approximatif ancré sur la [table NASA du 6 janvier 2000](https://eclipse.gsfc.nasa.gov/phase/phases1901.html) et la [période synodique moyenne](https://eclipse.gsfc.nasa.gov/SEhelp/moonorbit.html), pas une éphéméride exacte ni un récit causal.

| Modèle | Exactitude équilibrée |
|---|---:|
| TWIN gelé | 56,32 % |
| Baseline native avec semaine | 49,35 % |
| Phase lunaire approximative | 48,54 % |
| Phase décalée de 90° | 49,02 % |
| Cycle arithmétique de 30 jours | 49,00 % |

La variante primaire répare trois décisions et en dégrade neuf face au modèle natif. Borne inférieure appariée à 95 % : −1,51 point. Les phases à 180° et 270° reproduisent celles à 0° et 90°, respectivement : inverser une colonne change son signe, pas l'information accessible au modèle. Pas de preuve pour ce signal et pas de recherche après coup d'une phase « optimale ». Le résultat n'est pas un test de tous les calendriers.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats et empreintes](aggregate.json). Deux exécutions identiques, aucune donnée ou sélection de la réserve 2022–26.
