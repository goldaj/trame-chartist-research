# VALID H+1 — Le token n’est pas reproductible à la clôture précise de chaque minute

Sur **69 heures** de trois jours, geler chaque minute à sa fin change au moins un des quatre champs bord-intérieur dans **45 heures (65,2 %)** par rapport au même flux final du collecteur. Le champ de volume change dans 45 h ; chacun des trois champs de trajectoire change dans 37 h. Aucune heure sans contexte.

Avec les réceptions à +100 ms, +250 ms ou +1 s à chaque minute, **0/69** des quatre champs changent, au seuil de comparaison absolu 1e-10. Même résultat en reconstruisant les minutes seulement à la clôture de l’heure. Les champs sont toujours calculés à partir des fragments de la minute de marché, pas d'une fenêtre chronologique déplacée. Cet échantillon ne prouve ni que 100 ms soit le délai minimal, ni que cela suffise sur une autre place, période ou pour TRAME en production.

Le [pilote H+1](../20261215_h1_m1_boundary_vs_interior/REPORT.md) lisait le bloc après une heure de garde, et non à chaque frontière minute. Rien n'invalide sa comparaison directionnelle à ce stade. Mais un modèle qui compose au fil de l’eau des tokens minute irrévocables ne doit pas assimiler l’archive finale à son flux de réception. Aucun nouveau score ; champs uniquement, avec source et empreintes inchangées. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
