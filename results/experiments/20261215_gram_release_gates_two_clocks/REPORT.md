# GRAM : « pas avant » ne signifie pas « déjà reçu »

Un token « disponible à l’enregistrement » lance 213 activations trop tôt sur 1 080 origines synthétiques. Le simple plancher `max(enregistrement, fin d’embargo)` en élimine 105 mais en laisse **108**. Connaître le premier instant possible ne suffit pas à savoir qu’une information est arrivée.

| Encodage | Trop tôt | Activations certaines ou présumées | Origines laissées indéterminées |
|---|---:|---:|---:|
| Horodatage administratif seul | 213 | 810 présumées | 0 |
| Plancher sans borne supérieure | 108 | 705 présumées | 0 |
| Fenêtre de disponibilité certifiée | 0 | 489 certaines | 216 |
| Plancher conservateur, pas de borne supérieure | 0 | 0 certaines | 705 |
| Reçu observé (référence) | 0 | 597 certaines | 0 |

Avec une borne supérieure attestée dans la fixture, le token `absent / indéterminé / présent` récupère 489 des 597 activations effectives avec garantie, et diffère 108 activations qui ont réellement déjà eu lieu mais ne sont pas prouvables. Les 108 autres indéterminations correspondent à des événements pas encore reçus. Deux horloges administratives peuvent être échangées sans modifier le plancher ; c’est bien l’intervalle entre possible et attesté qui contient l’ambiguïté. Sans borne supérieure fiable, ne pas annoncer un disponible par simple dépassement du plancher.

Application envisagée : séparer dans un token monde « date administrative », « réception connue » et « incertitude ». L’[audit NVIDIA/EDGAR](../20261215_world_nvda_earnings_edgar_clocks/REPORT.md) ne fournit pas de borne supérieure de réception ; le délai de deux cases **n'est pas une hypothèse sur EDGAR**. Il n’y a ni décompte de marché ni prévision dans ces résultats.

[Protocole](PROTOCOL.md), [fixtures et code](check.js) (`node check.js`), [métriques](metrics.json). Énumération exhaustive de tous les triplets et origines sur la grille fixe.
