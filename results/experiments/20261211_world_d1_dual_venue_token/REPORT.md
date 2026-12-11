# WORLD · Fusion Bitstamp + Bitfinex : pas de gain du token de deux marchés

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/world_d1_dual_venue_token.py). Deux replays identiques. 1 279 origines TRAIN et **729 jours communs** évalués, compte tenu des 31 clôtures et du témoin à retard plus long. Même cible Bitstamp, même famille de tête, pas d'ajustement à l'évaluation. **Ce pilote ajuste partout où les entrées sont disponibles**, à la différence du [transfert nominal gelé](../20261211_valid_d1_nominal_bitfinex/REPORT.md), utilisé seulement aux fermetures.

| Bras | Précision équilibrée |
| --- | ---: |
| TWIN | 56,473 % |
| Bitstamp seul | 55,922 % |
| Bitfinex seul | 55,093 % |
| Concaténer les deux | 55,043 % |
| Bitstamp + masques | 55,723 % |
| Relations et interactions des deux voix | 54,236 % |
| Relations avec Bitfinex retardé d'un jour | 54,718 % |

- Les interactions changent 90 décisions sans améliorer TWIN : Δ −2,237 points, IC95 % apparié [−4,859;+0,285] points. Brier 0,246962 contre 0,246479. Le premier flux seul est meilleur que la fusion intégrale.
- Les rendus linéaires « deux colonnes concaténées » et « somme et différence orthogonalement normalisées » diffèrent au plus de 1,11e−16 en probabilité dans ce test. Dupliquer Bitstamp à norme conservée reproduit également Bitstamp seul. Aucun de ces alias ne crée une nouvelle information ou une nouvelle grammaire canonique.

On n'en déduit pas que S&P 500, or, emploi ou autres actifs n'aideront pas. Deux échanges **du même actif** ne suffisent pas à élargir le signal brut ici. Réserve fermée, pas de promotion. [Métriques](metrics.json).
