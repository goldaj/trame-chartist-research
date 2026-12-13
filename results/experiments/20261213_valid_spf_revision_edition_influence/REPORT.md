# VALID · Une seule édition suffit à effacer le petit gain SPF glissant

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)

| Règle sur sept jours | Δ BA vs TWIN | Éditions + / − / = | Δ après retrait d’une édition | Δ sans éditions 2020 |
|---|---:|---:|---:|---:|
| Révision à trimestre fixe | −0,406 pt | 5 / 12 / 0 | −0,559 à −0,220 pt | −0,389 pt |
| Variation à horizon glissant | +0,127 pt | 9 / 8 / 0 | **−0,025 à +0,263 pt** | +0,144 pt |

Retirer une édition signifie revenir à TWIN pour ses sept jours sans changer le poids des classes ni le dénominateur de 1 826 jours. Le petit gain **ne dépend pas des parutions de 2020**, qui contribuent −0,017 point, mais il n’est pas stable au retrait d’une seule parution. Par rapport au calendrier seul (hausse dans la fenêtre), la variation glissante fait +0,457 point avec seulement **huit éditions** qui différencient les deux bras (cinq positives, trois négatives, neuf nulles). Ce calendrier est un comparatif sur la modification, **pas** la référence à battre. La révision à cible fixe reste négative contre TWIN dans tous les retraits.

Ce n’est ni un test indépendant ni une sélection des meilleures éditions. Ne pas retirer rétroactivement l’édition défavorable ou promouvoir l’horizon glissant sur ces mêmes dates. Deux scores des pilotes reproduits à 1e-8 près, deux relectures des résultats, aucun fit ni accès à la réserve. Rejeu `python run.py ARCHIVE_LOCALE_TWIN ../20261213_world_spf_recess_2017_2021_register/register.json`.
