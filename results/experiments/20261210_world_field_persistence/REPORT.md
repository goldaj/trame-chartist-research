# WORLD · Le champ d’efficacité BTC ne fait pas mieux que sa propre inertie

Sur les paires de clôtures contiguës et nouvelles, on compare les décisions marginales gelées à une simple répétition du champ précédent. Les chiffres ci-dessous portent sur les **champs d’un token**, pas sur la direction du prix futur du BTC.

| Champ BTC | H+1 modèle / répétition (6 598) | J+1 modèle / répétition (273) |
|---|---:|---:|
| Signe d’efficacité du chemin | 79,15 % / 79,15 % | 77,66 % / 77,66 % |
| Signe du dernier mouvement | 52,94 % / 47,88 % | 53,85 % / 44,69 % |
| Sens de la première rupture | 59,59 % / 46,88 % | 56,41 % / 44,32 % |

Le modèle n’anticipe **aucun** des 1 376 changements d’efficacité BTC à l’heure, ni des 61 à la journée : ses choix sont la répétition exacte sur ce support. Idem pour ETH/BTC. L’or négocié PAXG montre une différence modeste à H+1 (71,20 % contre 70,82 %) et négative à J+1 (78,39 % contre 79,85 %). Les champs de dernier mouvement et première rupture apportent en revanche des choix différents. Ce diagnostic ne démontre ni supériorité statistique indépendante ni capacité à prévoir la direction future du prix. Il n’indique pas de supprimer les champs : plutôt d’ajouter systématiquement un comparatif de répétition pour ne pas prendre l’inertie pour un signal.

Pas de fit. Deux sorties identiques. Rejouer WORLDHOUR et WORLDTOKEN pour recréer les archives privées, puis lancer `PYTHONPATH=. python research/trame_parallel/world_field_persistence.py <archive_h1> <archive_d1>`. Réserve 2022–26 fermée.
