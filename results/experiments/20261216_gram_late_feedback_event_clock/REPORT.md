# GRAM — Une réponse tardive ne rajeunit pas le token correspondant
Tous les chiffres sont issus d'une fixture, pas d'un marché. Dans la suite simulée à régimes alternés, pondérer les labels déjà reçus par **l'âge du token** plutôt que par leur date d'arrivée donne **61,51 % contre 60,47 %** sur l’ensemble (Brier 0,23426 contre 0,23688). Le compteur intégral sans oubli n'atteint que 50,03 % sur l'ensemble, mais est **moins mauvais dans les 16 premiers pas après rupture** (Brier 0,25422 contre 0,33007). Un modèle qui vient de bien apprendre l'ancien régime le transporte au nouveau.

En régime constant à 0,5, aucun oubli n'aide le Brier : 0,25032 pour le compteur intégral, 0,25335 et 0,25343 avec oubli. Le témoin à réponse disponible après un pas est un compteur intégral à latence optimiste, **pas** une borne oracle sur l'oubli. Modifier les labels non encore arrivés ne modifie aucune prévision ancienne ; inverser l'ordre des arrivées simultanées ne modifie pas les résultats, à la précision numérique.

Pour une prochaine expérience : noter séparément date de l'événement, date de réception et instant où l’on prédit. La règle « prévision, notation, apprentissage » ne suffit pas à définir le poids accordé à une réponse tardive. Aucun score de BTC, aucune réserve lue.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.js) · [Résultats complets](results.json).
