# D1-331 ECBSTRESS — huit décisions régulières et une urgence

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/ecbstress_d1.py) · [Agrégats et sources](metrics.json)

Huit communiqués réguliers de la BCE 2020 correspondent aux dates du calendrier ; sept triplets de taux résolus, tous [0, +25, −50] pb. Le triplet du 10 décembre n'est pas résolu par ce parseur, aucune imputation. Le [communiqué d'urgence du 18 mars](https://www.ecb.europa.eu/press/pr/date/2020/html/ecb.pr200318_1~3949d6f266.en.html) est un événement séparé, hors de ces huit dates.

Enveloppe PEPP : **750 Md€** au lancement, **1 350 Md€** en [juin](https://www.ecb.europa.eu/press/pr/date/2020/html/ecb.mp200604~a307d3429c.en.html) (+80 %), **1 850 Md€** en [décembre](https://www.ecb.europa.eu/press/pr/date/2020/html/ecb.mp201210~8c2778b843.en.html) (+37,0 % sur juin). Les deux différences correspondent aux montants explicitement annoncés (+600 et +500 Md€), au-delà du simple mot-clé PEPP. Ne pas confondre enveloppe, débit mensuel et actifs effectivement acquis.

Sept requêtes bornées, deux caches réutilisés, deux agrégats identiques. Une première lecture a rejeté la tournure de décembre pour l'extension ; la seconde admet explicitement les deux formes sans imputer le taux non résolu. Aucun horaire de réception ni date d'effet déduits ; D+2 00:00 UTC est une garde simulée, pas un paquet d'époque certifié. Aucun modèle, aucun prix BTC, réserve fermée. Commande : `PYTHONPATH=$PWD python research/token_grammar/ecbstress_d1.py daily331/metrics.json`, après récupération selon `urls` et conservation des caches D1-325/326.
