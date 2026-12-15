# GRAM — Le dernier prix peut être exact avant que la bougie soit complète

Sur 24 scénarios simulés, le dernier échange selon l’horodatage de marché est déjà connu quand la prévision est émise. Seul un échange antérieur peut arriver après cette frontière. L’ordre de marché est préservé lors de la reconstruction ; un message qui arrive en dernier n’est pas nécessairement le close.

| Champ validé par comparaison à un historique intégral | Cas concordants à la frontière |
|---|---:|
| Close et signe | 24/24 |
| Extrêmes | 16/24 |
| Volume | 12/24 |
| OHLCV complet | 12/24 |

Dans les douze cas avec retard, le volume diffère toujours et le range dans huit cas. Une preuve qu’aucun événement manque jusqu’à la fin de barre certifie les douze autres sans erreur dans la fixture. Une heure close **sur l’horloge** n’a pas forcément la même disponibilité pour le sens, les mèches et le volume.

Pour TRAME : enregistrer la fermeture ou l’état provisoire des traits, vérifier par champ et rejouer le token uniquement avec les entrées attestées. Si l’arrivée complète n’est pas prouvée, distinguer un champ manquant d’une absence de mouvement. Ce résultat explique pourquoi le [lot Bitstamp Tardis](../20261215_world_bitstamp_receipt_skew_audit/REPORT.md) mesure les extrêmes et volumes séparément du dernier prix ; il ne détecte pas en lui-même de retard réel. [Protocole avant mesure](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
