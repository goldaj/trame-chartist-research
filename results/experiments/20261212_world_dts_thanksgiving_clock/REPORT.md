# Thanksgiving : même un calendrier lundi–vendredi publierait un jour trop tôt

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). Du 22 au 30 novembre 2021, l’API DTS donne **six dates du compte principal**, toutes conformes au calendrier attendu, et **cinq raccords exacts** entre deux soldes consécutifs. Le 25 n’a pas de ligne ; le caractère férié est confirmé indépendamment par le [calendrier du Trésor de l’époque](https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42021.pdf), pas inféré du trou.

En appliquant la [règle du bulletin](https://fiscaldata.treasury.gov/static-data/published-reports/dts/DailyTreasuryStatement_20211217.pdf#page=3) au relevé du 24, l’heure théorique est vendredi 26 à **21:00 UTC**. Un calendrier lundi–vendredi sans fériés l’introduirait **24 h trop tôt**. Pour le relevé du 26, le prochain jour civil serait **48 h trop tôt**, alors que le calendrier lundi–vendredi donne la bonne borne théorique. Aucune heure de réception historique ni garantie de millésime.

Sonde rejouée une fois après correction d’un nom de variable local ; aucune limitation ni autre source interrogée. Rejeu `python check.py`, aucun solde brut, score, ordre ou accès à la réserve.
