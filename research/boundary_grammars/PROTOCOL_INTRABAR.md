# TRAME · Ruptures géométriques à l'intérieur de la bougie

Suite exploratoire définie après la mesure des cinq grammaires et avant tout calcul de ses prévisions. Dans le premier essai, la géométrie à H+1 dépasse de 0,827 point le témoin de synchronisation retardée. Cette observation sur 2017–2021 motive un transfert d'échelle. Les mêmes années sont réutilisées et ne fournissent aucune confirmation indépendante.

## Hypothèse et observation

À chaque clôture native, déterminer si le cours vient de rompre un couloir à une échelle plus fine. H+1 lit la bougie horaire et la dernière bougie de cinq minutes entièrement close à cette heure, issue des minutes Bitstamp épinglées. J+1 lit la bougie journalière et la dernière bougie horaire entièrement close à la clôture UTC. Les deux échelles ont leur propre historique causal et le même encodeur géométrique à 22 champs du premier essai.

Construire les cinq minutes à partir des cinq observations M1 consécutives, étiqueter par l'heure de clôture et réinitialiser les couloirs à chaque lacune. Qualifier un cas avec au moins 64 sous-bougies consécutives et une clôture fine à moins d'un point de base ou exactement un point de base de la clôture native en valeur absolue logarithmique. Les origines sans couverture reçoivent la probabilité du modèle natif. Entraîner les variantes fines sur les cas qualifiés du TRAIN. Vérifier le nombre de cas, les dates, les étiquettes, les priors et les archives des deux références contre les mêmes cohortes du premier essai.

## Bras gelés

Même forêt de 48 arbres symétriques, graines et régularisation du premier essai. Aucune référence historique en entrée du modèle.

1. Encodeur natif seul, reproductible à partir du premier essai.
2. Encodeur fin seul.
3. Concaténation des deux encodeurs à leurs dates réelles de rupture.
4. Concaténation avec rupture fine périodique toutes les 6 et 18 sous-bougies.
5. Concaténation avec les deux calendriers fins décalés de 31 sous-bougies.
6. CUT/TWIN reproduit. Moyenne moitié-moitié de la concaténation dynamique et de la référence à titre descriptif.

Conserver les cinq plis annuels 2017–2021, l'embargo de 20 unités natives et la décision par comparaison à la prévalence du train. Contraste primaire de la concaténation dynamique contre chacun des deux encodeurs seuls, les deux concaténations témoins et le repère. Dix comparaisons en comptant les deux horizons, borne inférieure unilatérale au quantile 0,05/10 et intervalle descriptif à 95 %, bootstrap mensuel apparié de 20 000 tirages, graine 20261207. Exiger toutes les bornes positives et quatre années sur cinq gagnantes contre le repère pour qualifier un candidat. Aucune grille de paramètres, aucune sélection sur les années ultérieures. Deux exécutions CPU, métriques et prédictions identiques, publications agrégées uniquement.
