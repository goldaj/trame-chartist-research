# H1-274 — SHELF, premier accès au carnet arrêté sur une redirection

L'[échantillon BTCUSD quotes du 1er juillet 2019](https://docs.tardis.dev/historical-data-details/bitstamp) est annoncé en accès libre, mais l'URL de téléchargement a répondu **HTTP 302**. Comme demandé dans le protocole, le collecteur n'a pas suivi la redirection. Aucun fichier de carnet reçu, aucun compteur réel calculé, ni ouverture de réserve, score ou fit. Cela ne démontre ni absence ni présence du fichier à l'arrivée.

Sur la fixture seule, la petite série confirme que l'horloge de réception écarte une cotation d'horloge exchange plus ancienne mais arrivée trop tard. Le motif de retrait puis retour atteint le seuil prévu, et un trou le casse. Pas de rejeu sur archive faute d'archive. Le point à résoudre est la destination et le chemin officiels avant toute nouvelle preuve. Pas de clé, frais ou redistribution ; les [conditions du fournisseur](https://docs.tardis.dev/legal/terms-of-service) distinguent données brutes et agrégats.

Protocole `f1a120e8b064f0f52d9875225d7e603bd9a21710`. Code `research/s3r_exotic/shelf_h1_274.py`. [Statut et empreintes](metrics.json).
