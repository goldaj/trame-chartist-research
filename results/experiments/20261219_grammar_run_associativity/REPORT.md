# Trois fragments : même rythme quel que soit le parenthésage

[Protocole gelé](PROTOCOL.md) · [Code](replay.js). Exécuter `node replay.js`. Deux sorties identiques.

- **0 écart sur 137 781 triplets** : les deux regroupements donnent exactement les six champs du balayage direct.
- **37 996 / 137 781** sous-estimations avec le témoin qui ne garde que les trois maxima locaux.
- **5 102 / 6 561** chemins changent au moins un champ de bord lorsqu'on les lit à l'envers, mais le maximum est invariant sur ce lot. Regrouper n'autorise pas à permuter.

Le résumé permet donc de chaîner les trois fragments testés sans relire leurs signes, à condition qu'ils soient adjacents, disjoints, dans le bon ordre et déjà clôturés. Pas de conclusion sur des fenêtres chevauchantes, sur la prédiction de direction ou sur les marchés. Aucun prix ni accès à la réserve.
