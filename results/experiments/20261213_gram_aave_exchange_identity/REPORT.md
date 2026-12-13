# GRAM · Le collatéral saisi n'est pas le volume vendu

Cinq traces synthétiques saisissent toutes **100 unités** de garantie. Les traces « transfert seul » et « vente directe » affichent les mêmes transferts ERC-20 dans la fixture. Seule la seconde contient un swap de sens authentifié. Une trace avec deux swaps opposés donne **40 unités vendues et 40 achetées**, et non un flux net vendeur de 40 ou 80.

| Trace | Ventes WBTC observées | Achats WBTC observés | Ventes − achats dans la trace |
|---|---:|---:|---:|
| Transferts seuls | 0 | 0 | 0 |
| Vente directe | 40 | 0 | +40 |
| Achat uniquement | 0 | 40 | −40 |
| Achat puis vente | 40 | 40 | 0 |
| aToken reçu | 0 | 0 | 0 |

Ces zéros signifient « aucun événement de ce type dans la fixture complète », pas « reçu manquant ». En production de données, conserver `inconnu` si reçu ou pool non vérifiés. Garder la saisie et le remboursement de dette à part ; ni 100 unités saisies ni un net de +40 dans la trace ne prouvent que ces unités précises de collatéral ont été revendues. Un flux net transactionnel ne mesure pas un flux global de marché, et peut cacher une vente effective. Cette fixture aide à qualifier le [candidat World Aave](../20261213_world_aave_receipt_fixture/REPORT.md), sans prétendre décoder une transaction réelle. Aucun score, aucune cible BTC. [Protocole](PROTOCOL.md) · [Code](replay.mjs) · [Agrégats](metrics.json).
