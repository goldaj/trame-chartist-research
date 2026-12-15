# GRAM — Une heure partiellement active n’a pas le même débit que son volume brut

Dans **576 comparaisons simulées**, classer les volumes horaires sans tenir compte de la durée active donne **174 étiquettes erronées**, dont **78 inversions strictes** du classement par débit. Exemple : 45 unités en 15 minutes battent 60 unités en une heure, même si le volume brut suggère l’inverse.

| Incertitude sur les minutes actives | Comparaisons certifiées | Certificats erronés | Erreurs avec durée centrale seule |
|---|---:|---:|---:|
| Aucune | 576 | 0 | 0 |
| ±5 minutes | 374 | 0 | 36 |
| ±15 minutes | 146 | 0 | 60 |

Le token compare les bornes des débits et garde « incertain » si elles se recouvrent, plutôt que d’inventer un ordre. La preuve par toutes les durées entières admissibles reproduit les décisions de la formule ; élargir une borne ne crée aucune certification. Une annonce de reprise ne fournit pas à elle seule une durée active exacte : utiliser une borne justifiée ou garder l’état non résolu. Hypothèse de fixture, aucun volume réel corrigé, aucun score BTC. Rejeu : `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
