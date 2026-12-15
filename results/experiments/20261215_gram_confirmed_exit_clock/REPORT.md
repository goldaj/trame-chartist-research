# GRAM — Confirmer deux fois stabilise peu le côté et rend la frontière moins stable

**2 187 mots**, chacun confronté à ses 14 substitutions d'un seul symbole. On fixe le label à l’instant où la règle le connaît, pas à l’instant du premier écart.

| Règle | Sorties détectées | Heure moyenne (si sortie) | Même instant et côté, si au moins une sortie | Même côté, si deux sorties |
|---|---:|---:|---:|---:|
| Immédiate | 2 186 | 1,50 | 78,58 % | 85,75 % |
| Deux symboles consécutifs du même côté | 1 610 | 3,81 | 53,42 % | 86,30 % |
| Délai fixe d’un pas | 2 184 | 2,49 | 78,60 % | 85,82 % |

La confirmation améliore marginalement le côté sur les paires où les deux versions ferment, mais la population y est plus petite et le moment de clôture est nettement moins invariant. Le délai fixe, lui, augmente artificiellement la stabilité de la trace horaire (83,16 % contre 80,10 % immédiat) en retardant l’écriture ; il ne rend pas le franchissement plus fiable. L’invariance des préfixes est vérifiée pour les trois règles. Si une telle confirmation est testée en marché, publier aussi le délai et la couverture, sans compter l’absence de sortie comme une meilleure précision. Pas de score de marché. `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
