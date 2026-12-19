# Bitstamp minute : une fenêtre 2017 vérifiée, une fenêtre 2018 non acquise

[Protocole](PROTOCOL.md) · [Code](check.py). Deux requêtes distinctes prévues, aucune répétée ni remplacée.

| Fenêtre UTC de 00:00 à 08:00 | Résultat |
| --- | --- |
| 10 mai 2017 | HTTP 200, paire BTC/USD, 480/480 lignes ordonnées conformes, zéro timestamp hors grille ou doublon ; 26 minutes avec volume nul |
| 10 mai 2018 | Délai de connexion expiré après 12 s, curl 28/HTTP 000 local ; pas de réponse ni de résultat sur la couverture |

Empreinte SHA-256 du corps 2017 lu : `72f217b5da6ce5a43bd50497f1b0819c75dc77aeaa6f3d2a6e6fd8d9335843ca`. La réponse brute n'est pas publiée ; le script n'écrit que les agrégats. Des minutes à volume nul ne sont pas des minutes manquantes et ne doivent pas être imputées. Une grille actuelle valide une fenêtre de reconstruction, pas un premier reçu historique ni un alignement déjà jugé des labels CUT. Pas d'ajustement, de prévision, de score directionnel, ou d’accès à la réserve.
