# Transfert horaire de la calibration de rang conditionnelle à la classe

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/c26b1ba7fbb7c43e1dd479e71fa2d50149d69676/results/experiments/20261227_h1_class_conditional_rank_calibration/PROTOCOL.md), seize archives BTC/USD H1 vérifiées, 4335 TRAIN S1 2018, 2208 CAL Q3 2018, 5118 TEST Q4 2018 puis 2019. 3 fits, 36 bras/rejeux, fixtures PASS et comparaisons directes. Score gelé, retour d'étiquette seulement après prédiction.

| TEST | Grammaire | RAW % | FIX % | ONLINE % | PERM % | Borne gain ONLINE vs RAW pp |
|---|---|---:|---:|---:|---:|---:|
| 2018Q4 | LAST | 56.794 | 56.794 | 56.794 | 56.794 | 0.000 |
| 2018Q4 | BAG | 54.706 | 52.249 | 53.458 | 52.249 | -2.690 |
| 2018Q4 | WORD | 54.553 | 54.553 | 54.153 | 53.979 | -0.948 |
| 2019AugSep | LAST | 54.903 | 54.903 | 54.903 | 54.903 | 0.000 |
| 2019AugSep | BAG | 51.316 | 52.000 | 51.316 | 52.000 | 0.000 |
| 2019AugSep | WORD | 54.051 | 54.051 | 54.051 | 53.779 | 0.000 |
| 2019NovDec | LAST | 57.119 | 57.119 | 57.119 | 57.119 | 0.000 |
| 2019NovDec | BAG | 54.415 | 55.387 | 54.415 | 55.387 | 0.000 |
| 2019NovDec | WORD | 51.698 | 51.698 | 51.698 | 51.959 | 0.000 |

- LAST : 5 118 décisions identiques dans les quatre bras. Le class-rank ne change pas l'orientation. WORD-FIX exactement RAW également.
- BAG-FIX = BAG-PERM exact par vecteur sur les trois fenêtres. Online change 444/2 208 décisions vs RAW en 2018Q4 (332 différences vs FIX), score inférieur à RAW ; ensuite exactement RAW sur 2 910 cas. Fixe et placebo modifient encore 432 et 499 décisions dans les deux DEV 2019, sans borne positive de gain vs RAW.
- WORD-ONLINE change 65 décisions en Q4, score inférieur et borne −0,948 pp ; puis RAW exact sur 2019. PERM différent : 166/122/117 changements vs FIX, aucun gain robuste. 
- Les méthodes de rang peuvent donc modifier le seuil et s'adapter à des réponses nouvelles, contrairement au J1 où les décisions étaient toutes identiques entre calibrages. Mais elles n'améliorent ni le score brut gelé de manière robuste, ni LAST en aucun TEST. La formule monotone du lot J1 explique la limite : aucun nouveau classement, aucune inversion de l'orientation simple. 
- Pas de garantie conformelle, ni choix de seuil post TEST, ni promotion. CUT non apparié, réserve fermée, données de recherche historique personnelle sans prix/poids/cas publiés.
