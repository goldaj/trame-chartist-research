# GRAM — Décider quel parseur fermera en premier

La proposition était de choisir la prochaine règle avant d’observer sa fermeture : parmi tous les prolongements de longueur trois, un seul des parseurs excursion/alternance doit pouvoir fermer en premier, sans égalité possible. **Aucune fermeture certifiée sur 65 536 mots**, même en autorisant certains futurs sans fermeture. Un simple décompte majoritaire des prolongements choisirait dans **47 268** mots et la proximité d’un seuil dans **52 984** : ces témoins n’apportent pas la garantie demandée.

Rejouer les états atteignables avec des suffixes de 1, 2, 3 pour établir si l’absence vient de l’horizon, de la simultanéité ou de l’automate choisi. Ce mécanisme n’est pas à envoyer en ajustement BTC tant qu’il ne produit aucune frontière de décision. Aucun accès à la réserve ni ajout canonique.

[Protocole](PROTOCOL.md) · [Métriques](METRICS.json) · [Code](../../../research/trame_parallel/gram_preclosure_winner_certificate.js).
