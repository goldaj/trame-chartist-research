# Répliquer le témoin d’ordre sur un lot minute distinct
 
Lot fixé : les huit heures Bitstamp du 15 octobre 2018 [qualifiées techniquement par H+1](../20261221_h1_bitstamp_m1_20181015_gate/REPORT.md), deux hashes exacts dans les agrégats. Aucun téléchargement supplémentaire. Conserver l’ancrage historique strict (open de la première cellule) pour rendre comparable le [premier essai](../20261219_grammar_native_bar_swap_201810/REPORT.md), sans remplacer l’heure incompatible par l’open au premier échange.
 
Rejouer les 59 permutations adjacentes par heure compatible, toutes énumérées, sans graine. A : mêmes première et dernière clôtures et mêmes extrêmes des clôtures minute. B : mêmes OHLCV horaires natifs. Comparer les désaccords A/B, les permutations identiques exclues du dénominateur, le changement de plus longue série non nulle sous B, et séparer les heures incompatibles. Invariants : conservation des gaps, close final, volume, et aller-retour exact. Témoin négatif : une minute supprimée doit violer la grille. Deux relectures identiques sur un CPU en moins de 60 s.
 
Ce contrôle ne teste ni l’identité avec la banque de labels gelée, ni la prévision. Il établit seulement si les témoins divergent aussi hors des 1–5 octobre ; huit heures n’offrent aucune validation directionnelle. Publier compteurs et code, pas de prix bruts, aucun accès 2022–2026.
