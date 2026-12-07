# H1-285 — BOOKTICK : 33 messages de carnet reçus, et un exemple de fuite temporelle réelle

L'[API de replay publique documentée](https://docs.tardis.dev/api/http-api-reference) a fourni la première minute UTC du 1er juillet 2019, canal Bitstamp `diff_order_book_btcusd`, sans compte, clé, redirection ou frais. Une requête, 65 333 octets gzip, deuxième lecture locale identique. Ce chemin est distinct du CSV au distributeur non vérifié.

- 33 objets dans le canal, 32 avec tableaux des deux côtés, un marqué généré, 31 horloges natives en microsecondes. Aucun inversement de l'horloge de capture, aucun autre jour, et aucun marqueur de déconnexion dans l'échantillon.
- Parmi les 31 appariements, médiane réception moins exchange : **1,286 s**. À 00:00:30 UTC, **un message était daté par l'exchange avant la coupure mais pas encore arrivé**. Ne pas utiliser l'horloge exchange comme unique date d'entrée du token.
- Ceci qualifie la structure et la coupure sur une minute, pas la continuité d'un jour, l'état précis du carnet, ni un gain de prévision. Le snapshot généré doit être isolé des mises à jour portant un temps natif effectif.

Protocole `1c52dcfa38c42290f003e6ff7223456049e6e282`. Code `research/s3r_exotic/booktick_h1_285.py`, commande de rejeu `python -m research.s3r_exotic.booktick_h1_285 --out exotic285`. [Compteurs et empreintes](metrics.json), sans diffusion des messages, prix ou tailles bruts. Aucun fit, réserve ou ordre.
