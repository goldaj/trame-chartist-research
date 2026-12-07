# H1-418 RRPQ2 — une mise à jour rétrospective invalide une horloge naïve

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/rrpq2_h1.py) · [Agrégats et URL](metrics.json) · [Pilote](../20261207_s3r_exotic_rrpwindow/REPORT.md)

**63 ON RRP ordinaires**, un exercice exclu et 64 autres opérations au T2 2021 dans l'[API de la Fed de New York](https://markets.newyorkfed.org/static/docs/markets-api.html). Les cinq opérations du pilote concordent exactement sur montants, taux et champs d'horloge utilisés. Pas d'opération ordinaire le 2 avril ([exception documentée avant la date](https://www.newyorkfed.org/markets/opolicy/operating_policy_210303)) ni le 31 mai ; aucun remplissage. Les 63 clôturent à 13 h 15 locale ; 53 au taux 0 avant le changement du 17 juin, 10 à 5 pb après. Le montant médian accepté est 4,39 fois plus élevé dans le second lot, mais ce contraste de période ne sépare ni le taux, ni la fin de trimestre, ni le régime de liquidité.

Le champ `lastUpdated` du **1er avril 2021** porte une date en septembre 2023 ; l'heure de première publication n'est pas récupérable par ce champ. Pour les 62 autres, les écarts entre fermeture et mise à jour vont de 30 secondes à 16 min 59 s sous hypothèse ET. La présence d'un horodatage de même jour ne le rend pas pour autant une preuve de l'heure du premier affichage. Garder les montants et la qualification d'horloge séparés.

Une requête de 95 818 octets, cinq recoupements mis en cache et deux agrégats identiques. Aucun fit, prix BTC ou réserve ; pas de redistribution du brut. Reproduction : sauvegarder la réponse en `exotic418/private/body` et le pilote sous son chemin précédent, puis `PYTHONPATH=$PWD python research/token_grammar/rrpq2_h1.py exotic418/metrics.json`.
