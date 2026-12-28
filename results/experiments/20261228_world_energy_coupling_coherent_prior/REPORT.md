# Couplage d'énergie monde : contrôle du prior cohérent
Préenregistrement ae6dc2a9373b61582448a7254a90f96481c743d7. **Contrôle méthodologique** du [lot précédent](../20261228_world_energy_coupling_breadth/REPORT.md), non nouvelle recherche de seuil. 16 SHA,64 fixtures, 20 triplets ; 40/40 BA historiques reproduites exactement. Pour chaque 8 fenêtres et 3 nouveaux bras, agrégation des vraisemblances par classe au modèle MARGINS : 24/24 max erreur 6,94×10⁻¹⁸. Le null indépendant de classe reconstruit avant ratio : 8/8 vecteurs, erreur max 1,11×10⁻¹⁶.

| Actif / fenêtre | LAST | COUNT | MARGINS | COUPLE | ROT | COHERENT-HYP | COHERENT-ROT | COHERENT-EQUAL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019–2019 | 51,005 | 51,968 | 54,296 | 54,562 | 54,213 | 54,562 | 54,213 | 54,562 |
| BTC 2020–2021 | 57,362 | 59,011 | 51,905 | 51,678 | 51,574 | 51,678 | 51,574 | 51,678 |
| ETH 2019–2019 | 56,510 | 53,396 | 54,346 | 54,081 | 53,816 | 54,081 | 53,816 | 54,081 |
| ETH 2020–2021 | 55,271 | 55,506 | 52,867 | 53,267 | 52,687 | 53,267 | 52,687 | 53,267 |
| XRP 2019–2019 | 58,100 | 56,689 | 59,412 | 59,487 | 59,849 | 59,487 | 59,849 | 59,487 |
| XRP 2020–2021 | 56,684 | 57,029 | 56,014 | 56,594 | 55,237 | 56,594 | 55,237 | 56,594 |
| LTC 2019–2019 | 53,709 | 54,332 | 54,962 | 54,429 | 54,429 | 54,429 | 54,429 | 54,429 |
| LTC 2020–2021 | 53,245 | 51,533 | 46,926 | 47,315 | 47,361 | 47,315 | 47,361 | 47,315 |

**Résultat.** 24/24 nouveaux vecteurs de décision exactement égaux à leur témoin d'origine (HYP et EQUAL contre COUPLE, ROT cohérent contre ROT) ; aucune réparation ni dégradation par changement de prior. Les NLL équilibrées diffèrent : variations new−old de −0,001994 à +0,012670, sans gain de direction. BTC COHERENT-HYP 54,562 % puis 51,678 % contre COUNT 51,968 % puis 59,011 %, bornes −3,343/−11,425 pp inchangées. Ce contrôle exclut le changement de prior comme explication du résultat directionnel négatif dans ces fenêtres. Aucun argument pour retuner la longueur ou le seuil, pas de promotion. 
64 évaluations/replays dont 40 replays vérifiés et 24 nouveaux ajustements, null 8 contrôles séparés non comptés. TRAIN 326 puis 691, DEV365/731 par actif. [Code](run.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Réserve fermée, aucun 60 % confirmé.
