# GRAM · Le bootstrap d’une seule période ne teste pas le changement de régime

Sur un exemple équilibré avec mêmes tailles et repère fixe, la première période donne **+6,25 points** et une borne 95 % **+4,75**. Dans un second régime où le lien s’inverse, on perd **5,75 points** ; le bootstrap de la première période n’a aucune façon de voir ce cas. Le candidat stable passe dans les deux périodes et le candidat qui n’ajoute rien ne passe dans aucune. Test exact, sans aléa.

Pour un prochain candidat J+1, réserver avant fit des fenêtres représentant au moins deux périodes chronologiques et conserver leur verdict même si l’une est négative. Cela protège de certains effets d’époque, pas de tout changement futur : confirmation prospective toujours nécessaire. Aucun marché, pas de score TRAME. [Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/gram_regime_stability_fixture.js) · [Métriques](metrics.json)
