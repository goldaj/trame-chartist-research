# GRAM · Sur huit pas, un seul échange de voisins reproduit le dépassement

Sur **65 536** mots de huit paquets, la première fermeture autorisant un seul dépassement coïncide exactement avec celle de la pile stricte après au plus un échange de voisins. **25 268** ferment dans chacun des deux bras, contre **26 196** pour le simple inventaire. Aucun préfixe de ce corpus ne sépare les deux règles. Le test ne recense donc pas deux segmentations différentes à cette longueur.

Le vérificateur par couplages confirme aussi l'équivalence avec **au plus un croisement**. Lors de la fermeture d'une paire, une lettre située au-dessus du partenaire correspond à une paire ouverte plus tard, encore non close : c'est exactement un croisement. Sommer ces profondeurs compte chaque croisement une fois. Par ailleurs, annuler après un échange adjacent suffit à produire un couplage initial à au plus un croisement : les deux seules positions dont l'ordre relatif change sont celles échangées.

La réciproque pour l'échange dans la **suite d'origine** n'est établie ici que par énumération jusqu'à huit pas. Ne pas l'extrapoler à des paquets plus longs sans tester des paires croisées séparées par des sous-mots entièrement annulables. Aucun modèle, données, score ou réserve. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
