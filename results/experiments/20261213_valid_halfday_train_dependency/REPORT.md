# VALID — le couplage des demi-journées n'a pas le même effet selon l'époque

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Fixture GRAM](../20261213_gram_halfday_coupling_identifiability/REPORT.md)

**1 441 jours d'apprentissage avant 2017**, direction exacte de clôture à clôture vérifiée par somme des deux rendements log. Dans chaque cellule, on compare les jours observés aux mêmes demi-rendements associés indépendamment. Les paires recombinées ne sont pas de nouvelles observations.

| Ère / signe du dernier jour achevé | Jours | Hausse observée | Marges découplées | Écart |
|---|---:|---:|---:|---:|
| 2013–14 / non-hausse | 340 | 50,59 % | 51,66 % | −1,07 pt |
| 2013–14 / hausse | 390 | 55,90 % | 59,86 % | −3,96 pts |
| 2015–16 / non-hausse | 327 | 59,02 % | 56,31 % | +2,72 pts |
| 2015–16 / hausse | 384 | 50,00 % | 51,98 % | −1,98 pt |

Après un jour sans hausse, le contraste change de sens ; après une hausse, il reste négatif sur les deux lots mais sa taille varie. **Ce ne sont pas des scores de prévision.** En particulier, recalculer la distribution jointe dans chaque cellule ne crée aucune information au-delà des fréquences empiriques de la cible si l'état n'a que ces deux valeurs. Pour un essai HORS TRAIN, tester une structure frugale qui conditionne séparément les demi-rendements à des traits causaux et transporte leur dépendance, en comparant également à une simple fréquence par état. Ne pas sélectionner les états après lecture. Deux replays exacts ; aucune bougie 2017+ chargée, aucun ordre.