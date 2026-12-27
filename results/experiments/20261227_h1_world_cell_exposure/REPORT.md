# Transfert horaire inter-actifs de la pondération d'exposition

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/edbdefc584066b9bf77c5188775eff2066776b60/results/experiments/20261227_h1_world_cell_exposure/PROTOCOL.md), douze empreintes natives vérifiées, 1428 TRAIN, 1418 DEV par actif (2019), 5 segments continus. Fixtures PASS, aucune réserve. 36 ajustements/rejeux (12 par cible). 

| Actif | Grammaire | Uniforme BA % | Exposition BA % | Perm BA % | Borne gain expos. vs propre uniforme pp | Repairs / harms vs propre |
|---|---|---:|---:|---:|---:|---:|
| BTC | LAST | 56.846 | 43.154 | 56.846 | -17.921 | 612 / 806 |
| BTC | COUNT | 55.594 | 56.846 | 55.594 | 0.391 | 42 / 25 |
| BTC | BAG | 53.099 | 53.915 | 51.773 | -2.138 | 425 / 412 |
| BTC | WORD | 49.938 | 50.131 | 49.067 | -0.548 | 22 / 19 |
| LTC | LAST | 53.737 | 53.737 | 53.737 | 0.000 | 0 / 0 |
| LTC | COUNT | 53.737 | 48.549 | 53.373 | -7.724 | 254 / 339 |
| LTC | BAG | 52.754 | 52.326 | 50.624 | -2.571 | 211 / 234 |
| LTC | WORD | 51.361 | 51.497 | 51.597 | -0.227 | 7 / 5 |
| ETH | LAST | 54.882 | 45.118 | 54.882 | -14.405 | 640 / 778 |
| ETH | COUNT | 54.528 | 50.971 | 54.652 | -5.461 | 195 / 253 |
| ETH | BAG | 51.699 | 53.466 | 51.699 | -0.197 | 240 / 222 |
| ETH | WORD | 50.872 | 51.149 | 51.070 | -0.080 | 7 / 3 |

## Conclusion

- BTC COUNT-EXPOSURE améliore son propre modèle brut de +1,252 pp, borne descriptive +0,391, 42 repairs/25 harms ; **mais ses 1 418 décisions deviennent exactement celles de LAST-UNIFORM (56,846 %)**. La correction retire du bruit apporté par les pairs, elle ne crée pas de capacité de prévision supplémentaire. 
- LAST-EXPOSURE inverse l'ensemble des décisions BTC et ETH (56,846→43,154 et 54,882→45,118). Les gains historiques relatifs en J+1 2015 ne valident donc pas le mécanisme ; sens de l'association peut être inversé par la pondération TRAIN. LTC inchangé pour LAST, COUNT-EXPOSURE 48,549 vs 53,737. Les poids permutés ne reproduisent pas ces inversions globales. 
- Les mots de 8 signes ont effectifs de Kish proches du nominal, comme en J+1 ; aucune amélioration de direction établie. La pondération de cellules par classe future disponible en TRAIN change l'estimation, ce n'est pas une correction de dépendance certaine.
- Aucun bras ne dépasse LAST-UNIFORM sur sa cible. Aucune promotion, aucun CUT apparié, réserve fermée. D1 et H1 donnent donc la même mise en garde : exposition = régularisation possible, mais parfois inversion du signal. Ne plus retuner cette famille sur ces lots. Données Bitstamp utilisées pour recherche personnelle historique ; aucun prix ou décision individuelle publié.
