# GRAM · Une ancre observable remplace le warm-up arbitraire

Pour les **18 états** du parseur réduit, le plus court mot qui les amène tous au même état est **`+---+`**, seul mot à longueur **5**. Il mène à un préfixe vide et à la règle répétition : il ne reste donc aucun ancien contenu de préfixe à transporter. La recherche a parcouru 61 sous-ensembles atteignables et vérifié la solution sur chacun des états et sur les 32 mots de longueur cinq. Une séquence constante de + laisse toutefois deux états possibles même après 48 signes ; la longueur seule n'est toujours pas une garantie. L'alternance complète est un témoin qui synchronise sur les longueurs testées, pas le mot minimal.

Une telle ancre autorise la lecture unique **après** sa détection intégrale ; elle ne permet pas de reconstruire les tokens qui ont précédé l'ancre ni de les requalifier. Prochain test distinct : compter séparément le délai jusqu'à la première ancre, les cas où elle ne vient pas, et les effets de couverture par régime sur une archive M1 ; pas de décision de marché sur cette fixture.

Deux calculs identiques. Aucun fit, marché, cible ou réserve. [Protocole](PROTOCOL.md) · [Code](replay.cjs) · [Métriques](metrics.json).
