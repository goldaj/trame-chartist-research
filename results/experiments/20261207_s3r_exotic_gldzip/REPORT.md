# H1-382 GLDZIP — archive sponsor confirmée

[Protocole](../../../research/s3r_exotic/PROTOCOL_382_GLDZIP.md) · [Code](../../../research/token_grammar/gldzip_h1.py) · [Mesures](metrics.json)

L'[archive historique du sponsor SPDR GLD](https://www.spdrgoldshares.com/usa/gld/) ignore la plage mais fournit un classeur complet sous le plafond : **HTTP 200, 545 515 octets**. Deux feuilles annoncées : `Disclaimer` et `US GLD Historical Archive`. Empreinte du classeur enregistrée ; aucune feuille ouverte, aucune valeur lue, aucun classeur conservé ni republié. Quatre fixtures, diagnostic rejoué à l'identique, un seul appel réseau.

Pour une qualification distincte, examiner les conditions et les en-têtes, puis isoler le **cours non ajusté de clôture de la part** sur un petit échantillon avant 2022. Ne pas confondre part, NAV et or spot. Dater l'utilisation au plus tôt avec une règle qui couvre décalage d'été et demi-séances, et conserver l'âge quand la bourse est fermée ; pas d'usage intrajournalier sans preuve. Aucun résultat de corrélation ou de prédiction BTC, réserve fermée.
