# GRAM — Multiplier les horizons glissants ne multiplie pas d’autant l’information

1 200 panneaux simulés de 84 jours, pas horaires indépendants et même vérité à 50 %. L'intervalle hebdomadaire est calculé avec douze blocs.

| Cible | Prévisions nominales par panneau | Couverture naïve à 95 % | Couverture hebdomadaire |
|---|---:|---:|---:|
| 24 h glissantes, chaque heure | 2 016 | 35,3 % | 94,0 % |
| Jour fixe UTC, une fois par jour | 84 | 92,7 % | 93,8 % |

La série glissante compte 24 fois plus de cibles, mais la variance de la proportion ne baisse que d'un facteur **1,42** dans cette simulation. Les fenêtres partagent jusqu’à 23 pas sur 24. Le contrôle par semaine récupère une couverture proche de nominale ici, pas une garantie pour BTC. Ajouter des réponses 24h calculées par heure peut être une expérience d’apprentissage, mais il faut noter sur la même cible J+1 fixe et contrôler le chevauchement dans la validation, plutôt que compter les lignes comme des jours indépendants. Aucun score de marché. `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
