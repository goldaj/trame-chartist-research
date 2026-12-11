# VALID · Deux découpages adaptatifs ne donnent pas assez de décisions à combiner

Rejoué sur les **43 800 origines communes** de [H1-1292](../20261211_s3r_exotic_two_token_scheduled_bands/REPORT.md) et [H1-1299](../20261211_s3r_exotic_learned_causal_cut_policy/REPORT.md). Cible, horloge, référence CUT et seuil canonique strictement identiques. Les prédictions et étiquettes restent privées ; le rapport n'expose que les agrégats. Deux calculs identiques.

- Les deux bras modifient **808** et **763** décisions. Comme 408 sont communes, un sélecteur entre CUT et ces deux bras ne peut agir que sur **1 163 heures (2,66 %)**. En supposant artificiellement que toutes ces positions deviennent des réparations dans leur classe réelle, plafonnement à **58,373 %** (58,446 % si toutes les positions étaient même dans la classe de poids maximal). Atteindre 60 % depuis CUT sur cette grille nécessite au minimum **1 825** réparations parfaites dans la classe de poids maximal, soit 4,17 % des heures.
- Les bras corrigent respectivement **376** et **364** erreurs de CUT, dont 188 communes, soit **552 corrections distinctes**. Un oracle qui conserve CUT lorsqu'il a déjà raison et choisit toujours le bras correct ailleurs n'obtient que **56,974 %**. Ce score est un **plafond**, pas un modèle déployable.

Portée : cela exclut l'atteinte de 60 % en ne routant que **ces deux ensembles de prédictions déjà calculés** sur ce lot. Ne pas l'étendre aux futures coupes, nouveaux modèles ou nouvelles entrées. Le prochain axe doit expliquer des erreurs différentes, pas seulement recalibrer ce sélecteur. Aucun accès à la réserve.

[Code](../../../research/trame_parallel/valid_h1_two_adaptive_oracle.py) · [Métriques](metrics.json).
