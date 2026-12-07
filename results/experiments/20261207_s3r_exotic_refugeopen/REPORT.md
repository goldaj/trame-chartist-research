# H1-373 REFUGEOPEN — qualifier S&P et GLD

[Protocole](../../../research/s3r_exotic/PROTOCOL_373_REFUGEOPEN.md) · [Code](../../../research/token_grammar/refugeopen_h1.py) · [Mesures](metrics.json)

L'export borné FRED SP500 (4–15 mars 2019) renvoie **HTTP 503**. La [fiche FRED](https://fred.stlouisfed.org/series/SP500) documente la série ; cette erreur de transport ne prouve pas l'absence des observations. Aucune reprise de cette requête dans ce cycle. Le lien sponsor [SPDR GLD](https://www.spdrgoldshares.com/usa/gld/) confirme **HEAD 200**, type XLSX, mais sans taille annoncée ; aucun corps téléchargé et ni schéma ni couverture vérifiés. Ne pas traiter une indication de format comme un corpus.

La clôture standard 16 h New York correspond à 21 h UTC le 8 mars et 20 h UTC le 11 mars dans le contrôle. Ce n'est pas l'horloge de première diffusion du fournisseur. Les demi-séances, jours fériés, et les champs GLD publiés le soir restent à traiter séparément. Deux requêtes, relecture locale identique. Aucun download de valeurs de marché, corrélation, fit, ordre ni accès à la réserve.
