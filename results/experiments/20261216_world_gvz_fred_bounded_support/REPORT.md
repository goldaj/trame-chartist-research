# WORLD — GVZ : l'URL Cboe répond, FRED borné n’a pas livré le panel
Le [lien CSV annoncé par Cboe](https://www.cboe.com/tradable-products/vix/vix-historical-data/) répond **HTTP 200** en HEAD et annonce `text/csv`. Cette requête ne récupère aucune observation et ne confirme pas le contenu du CSV. Le [CSV FRED borné à août 2008–décembre 2021](https://fred.stlouisfed.org/graph/fredgraph.csv?id=GVZCLS&cosd=2008-08-01&coed=2021-12-31) a expiré en lecture, et l'essai limité à 2021 a également expiré. Un timeout n’est pas un trou de cotation.

**Pas de panel GVZ téléchargé ni comparé à GLD, pas de test de marché.** Pour reprendre sans consulter la période de réserve, chercher une version historique statique datée avant 2022 ou un autre export qui respecte une borne serveur. Vérifier séparément la disponibilité des clôtures à la date d’origine ; l’existence du lien n’en tient pas lieu.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Diagnostic](results.json).
