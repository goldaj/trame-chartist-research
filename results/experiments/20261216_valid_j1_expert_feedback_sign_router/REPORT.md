# VALID — Apprendre à choisir entre deux experts J+1 après chaque clôture : pas d’avantage reproduit

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Routeur à retour dès clôture | **58,048 %** | 54,280 % |
| Même routeur, vérité retardée de 7 jours | 57,982 % | 54,855 % |
| Même routeur, experts tournés | 57,086 % | 55,644 % |

En 2020 il y a 115 jours de désaccord et 87 avec historique de routage suffisant ; le routeur choisit un expert 54 fois, mais ne change que **41** décisions de TWIN (22 réparations et 19 dégradations). L’avantage de +1,396 point contre TWIN reste incertain, [−1,124 ; +3,840], et le Brier n’est pas meilleur. En 2021 il y a 87 désaccords, 51 cas avec assez d’historique, 8 sélections autres que TWIN et seulement **7** décisions changées (1 réparation, 6 dégradations). Le routeur prend alors seulement la coupe à mi-volume. L’apprentissage en temps réel ne bat pas le délai de sept jours ni les experts tournés de manière reproductible. Les plafonds de l’oracle [publiés séparément](../20261216_valid_j1_volume_extrema_overlap/REPORT.md) ne sont pas atteints par cette règle.

Le score du routeur dépend des réponses closes, fenêtre 90 jours, minimum 12 exemples avec contexte apparié et avantage net de deux, aucun réglage après lecture. La mutation de toutes les futures réponses laisse intactes les décisions antérieures à la disponibilité, y compris au retard simulé. Exécution CPU un fil : `python check.py pressure.py volume.py parent.py loader.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée ; aucune donnée par cas publiée.
