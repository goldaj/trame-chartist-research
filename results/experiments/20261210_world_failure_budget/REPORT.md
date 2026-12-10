# WORLD · Corriger le calendrier macro ne suffit pas à prévoir le token entier
On repart des prévisions gelées, sur **6 599** heures et **274** jours. Le mot entier est exact dans 143 et 6 cas, respectivement. L’erreur typique concerne plusieurs blocs en même temps : au moins deux blocs sont faux sur **5 419 heures** et **228 jours**. Le bloc PAXG reste le plus gros contributeur individuel, mais le bloc BTC et le bloc ETH sont proches.

| Diagnostic rétrospectif (pas un modèle) | Mots exacts H+1 | Mots exacts J+1 |
|---|---:|---:|
| Prévisions réellement émises | 143 | 6 |
| Si BTC/USD seul était toujours exact | 437 | 17 |
| Si ETH/BTC seul était toujours exact | 474 | 18 |
| Si PAXG seul était toujours exact | 555 | 23 |
| Si M2 et IPC étaient toujours exacts | 143 | 6 |
| Si les trois blocs de marché étaient toujours exacts | 6 578 | 256 |

Un « oracle » remplace les blocs par la vérité après coup pour attribuer les erreurs ; ses valeurs ne sont pas atteignables par ce protocole et ne sont **pas** des scores BTC. Même sur les 17 transitions avec événement macro à chaque horizon, corriger fictivement les deux blocs macro ne suffit jamais à rendre le mot complet exact : un bloc de marché au moins se trompe aussi. Les calendriers restent donc utiles mais ne constituent pas le principal frein à l’exactitude complète. Mieux vaut mesurer séparément l’état, le contenu de chaque bloc et l’exactitude conjointe, et travailler les contenus de marché en parallèle de la qualification macro.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/world_failure_budget.py) · [Décomposition et empreintes](metrics.json). Deux lectures identiques, aucune donnée ou prévision individuelle publiée, aucun réajustement ni réserve ouverte. Passer les archives privées originales WORLDHOUR puis WORLDTOKEN au script.
