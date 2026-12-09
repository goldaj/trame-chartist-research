# D1-649 · ECBREFERENCEBRIDGE — pont vers le CSV non vérifié

**Audit de source, pas de nouveau backtest.** [Protocole gelé](PROTOCOL.md) au commit `4a9a91b5690eba8a6ccf9a5140803b7dda066082`. Le pilote devait confronter quatre valeurs (NOK et USD sur deux jours) à leurs PDF d'époque. La requête SDMX bornée n'a livré aucun octet depuis le poste cloud (code curl 28 : délai de 12 secondes, aucun statut HTTP). L'ouverture indépendante de cette URL via l'outil de recherche n'était pas accessible non plus. Les [exemples officiels](https://data.ecb.europa.eu/help/api/data-examples) documentent la syntaxe des bornes et des séries multiples ; ils ne prouvent pas que la requête renvoie des lignes.

```sh
curl --fail --silent --show-error --proto '=https' --max-filesize 1048576 --max-time 12 \
  -o ecb.csv -w '%{http_code} %{size_download}\n' \
  'https://data-api.ecb.europa.eu/service/data/EXR/D.NOK+USD.EUR.SP00.A?startPeriod=2016-06-30&endPeriod=2016-07-04&format=csvdata'
```

Ancres originales : [30 juin](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2016/06/20160630.pdf) et [1er juillet](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2016/07/20160701.pdf). Zéro comparaison CSV/PDF aboutie, sans interpréter cela comme une divergence ou une absence de données le 4 juillet. La voie par PDF daté reste utilisable pour éprouver ponctuellement la provenance et le calendrier. Aucun historique diffusé, aucun score BTC calculé, aucune réserve consultée. TWIN reste la référence quotidienne : 54,52 %.
