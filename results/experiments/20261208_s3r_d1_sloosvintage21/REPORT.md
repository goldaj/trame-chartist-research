# D1-397 SLOOSVINTAGE21 — les effectifs concordent dans les quatre PDF
[Protocole](PROTOCOL.md) · [Code](../../../research/s3r_d1/sloosvintage21_d1_397.py) · [Agrégats](metrics.json)

Les quatre PDF de 2021 et leurs tableaux HTML contiennent les mêmes **48 cellules d'effectifs** pour les conditions de crédit C&I des grandes/moyennes et petites entreprises : cinq réponses et un total, pour chacune des deux classes à chaque édition.

En particulier, le [PDF de juillet](https://www.federalreserve.gov/data/documents/sloos-202107-fullreport.pdf) déclare le 2 août à 18 h UTC et contient les mêmes douze chiffres que son [tableau HTML](https://www.federalreserve.gov/data/sloos/sloos-202107-table-1.htm), également daté du 2 août. La date affichée du [résumé HTML](https://www.federalreserve.gov/data/sloos/sloos-202107.htm) est le 3 août. La concordance soutient une borne fondée sur le PDF pour ces valeurs ; elle ne révèle pas la première disponibilité réseau.

Le pilote H1-479 a exclu cette édition selon son protocole ; le résultat historique reste intact. Pas de jointure BTC ni d'ajustement dans cet audit. Rejouer `python research/s3r_d1/sloosvintage21_d1_397.py` après D1-387 et H1-472. Captures vérifiées par empreintes et agrégat reproduit à l'identique ; SHA-256 `a3b338809a962e70017325eab88878e690175eab8c893ce2dc0c75470cf5a962`. Réserve 2022–26 fermée.
