# WORLD · Audit d’horloge ON RRP

- Source gelée : [NY Fed, résultats historiques](https://markets.newyorkfed.org/api/rp/results/search.json?startDate=2019-01-01&endDate=2021-12-31), 2019–2021, SHA-256 `ee67327bb7197773637a3c324748854722ef7f03377febc7738e06cd7d51aaa1`. Reprendre seulement Reverse Repo / Overnight / Results / Treasury / clôture 13:15.
- Compter dates absentes, latences par rapport à la clôture sous l’hypothèse heure de New York, mises à jour d’un autre jour, plus tardives que 14:00 ou après minuit UTC avec cette hypothèse ; distinguer EST et EDT. Contrôler que l’empreinte et les dates uniques correspondent.
- `lastUpdated` n’est pas une preuve de l’heure de première publication. Si le champ est une correction ou n’a pas de fuseau vérifiable, ne pas qualifier une nouvelle couverture intrajournalière. Garder la jointure antérieure date+1 UTC comme hypothèse d’étude, à réexaminer si un résultat porte un horodatage postérieur. Pas de BTC, fit, score ou réserve ouverte.
