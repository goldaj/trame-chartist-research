# Pilote ZECUSDT : arrêté avant lecture des données

[Protocole](PROTOCOL.md). Les six ZIP BTCUSDT et leurs fichiers CHECKSUM ont répondu HTTP 200. Les six requêtes ZECUSDT (trois mois train, trois mois test) sont arrivées à la limite de 10 s sans réponse HTTP ; les archives du contrôle précédent n’étaient pas présentes dans cet environnement pour le train. Aucun fichier ZECUSDT n’a été lu pour ce pilote.

La règle n’autorise qu’une tentative par objet dans ce passage. La disponibilité du marché lui-même n’est pas remise en cause par ce délai. Ne pas remplacer ZECUSDT par ZECBTC et ne pas calculer de score sur le seul BTCUSDT. Test non lancé, aucun horizon ou seuil changé, réserve fermée.