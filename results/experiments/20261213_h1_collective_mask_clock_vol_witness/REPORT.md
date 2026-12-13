# H1 · Sur le support commun, l’union passe juste sous 60 % même avec un oracle

Les **8 634** origines admissibles aux deux grammaires gardent ensemble **1 191** alertes (3 de moins que l’union brute). Une de ces trois alertes écartées contenait une erreur CUT. L’union appariée ne peut donc plus corriger que **542** erreurs distinctes. Sur l’année entière avec CUT ailleurs, son plafond exact est **59,997456 %** ; l’arrondir à 60,00 % serait trompeur.

| Masque | Origines | Taux d’erreur réel | Témoins appariés | Témoins ≥ réel |
|---|---:|---:|---:|---:|
| Trois états | 514 | 45,53 % | 45,48 % | 511/999 |
| Quatre états | 724 | 45,72 % | 47,28 % | 851/999 |
| Union dédupliquée | 1 191 | 45,51 % | 46,43 % | 803/999 |

Les témoins conservent le mois, l’heure UTC, la confiance CUT et la bande d’amplitude relative déjà connue. Plusieurs origines se chevauchent ; les 999 tirages sont un contrôle descriptif, non des réplications indépendantes. L’union ouvre des erreurs parce qu’elle couvre de nouvelles dates, pas parce que ces dates concentrent plus d’erreurs que des origines comparables. Pas de modèle ni de score réalisé, réserve fermée. SHA des deux scripts et exécution comme dans [l’audit VALID](../20261213_valid_h1_collective_mask_union/REPORT.md). [Protocole](PROTOCOL.md) · [Code](clock.py) · [Métriques](metrics.json).