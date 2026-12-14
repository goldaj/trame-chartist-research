# Triangle BTC–ETH–PAXG : l’aire exacte réduit les faux tokens H2

Sur 8 694 fenêtres de six rendements H1, conserver l’aire interne de chaque bloc de deux heures restitue l’aire exacte aux frontières (écart numérique <3×10⁻¹⁰ pb²). Cela ne reconstitue pas les excursions intra-bloc.

| Seuil | Vue H2 | Omet des émissions H1 | Crée une émission absente de H1 | Premier signe différent sur support commun |
|---|---|---:|---:|---:|
| 400 pb² | aire interne conservée | 39 | 0 | 361 |
| 400 pb² | seuls rendements H2 | 120 | 4 | 3 919 |
| 1 600 pb² | aire interne conservée | 198 | 0 | 455 |
| 1 600 pb² | seuls rendements H2 | 690 | 101 | 2 766 |

L’aire approximée peut même produire une première émission plus tôt que le pas fin (50/164 cas), impossible quand on conserve l’aire exacte aux frontières. La composition est donc un outil de compression du calcul d’aire, pas une justification pour remplacer les clôtures H1 par H2 dans le décodeur. Aucune cible, pas de performance, réserve fermée.

Rejouer avec le [chargeur Binance](../20261214_valid_gold_numeraire_area/valid_gold_numeraire_area.py) à côté du [script](valid_triangle_block_area_market.py). [Protocole](PROTOCOL.md) · [Mesures](metrics.json).