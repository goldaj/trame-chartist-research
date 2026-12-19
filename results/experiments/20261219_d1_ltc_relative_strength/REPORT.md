# Force relative LTC/BTC J+1 : gain apparent, incertitude trop grande

Sur 731 clôtures BTC appariées, **57,150 %** de balanced accuracy contre **56,317 %** TWIN (+0,833 pt), **56,274 %** pour BTC seul (+0,876 pt) et **56,047 %** pour le résidu décalé (+1,103 pt). Bornes unilatérales 95 % respectivement **−1,733**, −0,066 et −0,419 pt. 60 réparations et 52 dommages, après 112 changements. **On ne retient pas ce résultat comme un progrès validé, ni comme motif de transport** selon la règle gelée, même si les trois écarts ponctuels sont positifs.

[API OHLC Bitstamp](https://www.bitstamp.net/api/) : avec une limite de 366, la réponse ajoute parfois au début le 31 décembre de l'année précédente (3/4 réponses). Le premier contrôle a donc arrêté le programme avant lecture des étiquettes. La sélection bornée par timestamp a rejeté ces lignes hors cohorte avant de lire les prix et aucune exclusion n'a été choisie en fonction des résultats. Les quatre années contiennent 365/365/366/365 observations LTC. 718 jours TRAIN 2018–19 ; aucun accès à la réserve. Deux runs CPU monothread à l'identique, agrégat SHA-256 `5a29868655e10d4d8b9bb31a4cce8d4cf24151dc32e201ae7679963492943241`.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Chiffres](metrics.json)
