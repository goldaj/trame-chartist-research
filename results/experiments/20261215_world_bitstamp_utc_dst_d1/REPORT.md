# WORLD — Bitstamp D1 : 24 heures UTC même quand New York n’en a que 23

Deux appels publics à la borne **14 mars 2021 à 23:59:59 UTC**. La bougie D1 est horodatée à **00:00 UTC**, les 24 bougies H1 de la même date existent et les **cinq champs OHLCV** correspondent exactement à leur agrégation décimale. Les minuits civils du 14 et du 15 à New York donnent 05:00 UTC puis 04:00 UTC le lendemain, soit 23 heures après le passage à l’heure d’été. Ce ne sont pas les frontières de la bougie BTC.

Le contrôle valide ici une fenêtre quotidienne Bitstamp sur 24 heures UTC, pas une journée NYSE/Arca, ni l’heure à laquelle la bougie a été reçue. Garder les horloges séparées pour les tokens reliant actions, or et BTC ; comparer une séance américaine à une clôture BTC demande de vérifier le support et la disponibilité, pas seulement la date affichée. Comme lors du [contrôle M1/H1](../20261215_world_bitstamp_m1_h1_window/REPORT.md), la consultation historique ne permet pas de prétendre que la ligne entière était déjà connue à la borne demandée.

Aucun prix ou volume brut, aucun score ou accès à la réserve. [Protocole avant appels](PROTOCOL.md) · [Code](check.py) · [Résultats](metrics.json).
