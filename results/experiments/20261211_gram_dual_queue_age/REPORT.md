# GRAM — Deux lectures de l’âge d’une excursion

Deux relectures identiques. Sur 1 586 premiers retours, la condition émet sur 306 mots, **exactement tous les retours de longueur ≥6**. Aucun témoin à durée et profondeur identiques ne sépare la clôture. L’âge total est toujours identique entre files ; aucun changement après troncature du futur.

La redondance s’étend à toute durée : une excursion primitive de longueur 2m garde sa première demande ouverte jusqu’à la fin en LIFO, donc âge maximal 2m−1. En FIFO, la iᵉ ouverture arrive au plus tôt à i−1 et la iᵉ fermeture au plus tard à m+i−1 ; aucun âge ne dépasse m. La différence est donc ≥m−1, suffisante dès m≥3. Les longueurs 2 et 4 sont l’unique retour simple et le seul retour primitif double, vérifiés directement. Ne pas tester ce seuil en marché ; examiner si **la dispersion des âges** distingue encore les formes à durée et profondeur constantes. Aucun score BTC.
