# VALID · Deux temps : ce que le retrait mesure vraiment

Audit indépendant de [GRAM](../20261211_gram_phase_paired_jackknife/REPORT.md). L’égalité d’histogramme rend le graphe orienté des paires eulérien : à chaque lettre, mêmes nombres d’arcs entrants et sortants. Pour tout potentiel scalaire f, la somme des f(arrivée) − f(départ) est donc **exactement zéro**. Ce témoin mesure une identité, pas une alternative à capacité comparable. Il est utile comme test unitaire ; sur BTC utiliser surtout le contrôle histogramme/durée et une vraie matrice antisymétrique alternative.

Sur 768 premières clôtures, 384 à 6 sont des triangles sans boucle. À 8, 288 sont des triangles accompagnés d’une boucle et 96 parcourent quatre arcs non bouclés. **Seulement 48/768 (6,25 %)** incluent une contribution non nulle de signe opposé au total. Les autres sont déjà unanimement orientés si on exclut les boucles. Ne pas attribuer une éventuelle amélioration au filtrage de signes contraires sans isoler ces 48 cas ou un support réel suffisant. La durée et l’unanimité sont des contrôles prioritaires.

Énumération indépendante JavaScript des 65 536 mots, [script Python](../../../research/trame_parallel/valid_phase_paired_cycles.py). Aucun accès BTC ni ajustement ; réserve fermée. Ne modifie pas le registre des grammaires testées.
