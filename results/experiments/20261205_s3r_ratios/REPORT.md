# TRAME · Rejeu des grammaires en ratios, pourcentages et niveaux relatifs

**Les ratios et niveaux aident surtout les grammaires courtes en horaire, pas automatiquement le token riche.** En H1 avec la tête directionnelle, la variante signée R-G1 passe de 51,99 % à **53,90 %** ; CX1-96 passe de 53,65 % à **53,49 %**. Aucune supériorité générale de la nouvelle représentation, et pas de preuve que le prix est mieux prévu que par une simple persistance.

[Protocole avant entraînement](../../../research/s3r_ratios/PROTOCOL.md) · [Outils et commandes](../../../research/s3r_ratios/README.md) · [Matrice complète](MATRIX.md) · [Agrégats par réglage avec empreintes](metrics.json.gz) · [Comparatif de référence](../20261205_s3r_btc/REPORT.md).

## Ce qui a vraiment changé

Les entrées précédentes n'étaient pas des prix en dollars : il s'agissait déjà de rendements logarithmiques en bps. Les nouveaux tokens décrivent **combien le mouvement représente relativement aux mouvements récents**, mais aussi **où la clôture se trouve relativement aux niveaux déjà observés** (écart à la moyenne, au haut, au bas, position/rang, ratio de volatilité). R-CX32 et R-CX96 gardent ces six champs dans le même token que les autres descripteurs de trajectoire. Les niveaux de comparaison ne lisent pas les positions suivantes. La cible, le réseau, les 20 rendements disponibles et les paramètres de l'entraînement ne changent pas.

**576 nouveaux ajustements**, dont 432 pour les six variantes principales et 144 pour les deux ablations. Chaque nouvelle version est appariée aux réglages de la passe précédente par horizon, objectif, largeur, profondeur, graine, empreinte du panel et empreinte de modèle initial. Moyennes sur 12 modèles par cellule, pas 12 échantillons indépendants. Train avant 2020, mêmes observations Bitstamp spot de 2020–2021 en MONITOR. Aucune cible 2022–2026 calculée ; aucune campagne confirmatoire, aucune exécution financière.

## Comparaison des six grammaires

Écart de balanced accuracy nouveau − ancien, en points de pourcentage. La balanced accuracy pèse autant la hausse que la baisse. La matrice fournit les scores absolus, les MAE prix/ampleur, le Brier, les intervalles mensuels et les résultats des quatre couples largeur/profondeur.

| Variante | J Huber | J Joint | H Huber | H Joint | M Huber | M Joint |
|---|---:|---:|---:|---:|---:|---:|
| R-G0a | −0,27 | +0,23 | −0,13 | +1,54 | −0,43 | +0,06 |
| R-G0b | +0,27 | −0,08 | +0,05 | +1,53 | −0,13 | +0,38 |
| R-G1 | +0,54 | −0,15 | +0,03 | **+1,91** | −0,35 | +0,07 |
| R-G2 | −1,10 | −0,59 | +1,00 | **+1,64** | +0,58 | +0,15 |
| R-CX32 | −0,08 | −0,22 | +0,05 | +0,13 | +0,51 | +0,08 |
| R-CX96 | −0,88 | −0,44 | **−1,44** | −0,16 | +0,01 | −0,16 |

## Lecture contradictoire

- **Horaire, objectif Joint (Huber + direction).** Les quatre grammaires courtes gagnent descriptivement de +1,53 à +1,91 point ; les intervalles mensuels de ces quatre deltas touchent ou traversent zéro avant même correction de multiplicité. R-G1 progresse en 2020 et 2021 dans ce panel. Son gain face à G1 est de +1,91 point, son avantage descriptif face à l'ancien CX1-96 n'est que **+0,25 point** (53,90 contre 53,65). R-G2 atteint 53,80 %, et son niveau absolu est plus élevé en 2020 (55,53 %) qu'en 2021 (52,08 %). Le résultat ne tient pas au déplacement d'une graine optimale : on conserve la grille entière.
- **Horaire, prix et amplitude.** R-G1 Joint baisse la MAE prix de 55,991 à **55,811 bps**, mais le témoin de persistance est à **55,477 bps**, et Ridge à 55,241 bps. Son erreur d'amplitude baisse de 48,808 à 48,339 bps. Le Brier skill de R-G1 reste légèrement négatif (−0,00217). R-G0a Joint atteint un Brier skill de +0,00034, trop petit pour parler d'un gain calibré établi. Le signal de sens n'est pas un gain généralisé de qualité de prévision.
- **Ablations en H1 Joint.** Pour G0b, le rendement précédent seul donne 51,99 %. Rééchelonner le mouvement seul donne **52,32 %** ; conserver le mouvement et ajouter les niveaux donne **52,94 %** ; cumuler les deux donne **53,52 %**. Les niveaux semblent expliquer une plus grande part du gain sur ce panneau, mais les intervalles face à G0b restent larges. Ce n'est pas une preuve que les niveaux apportent une information indépendante des rendements dont ils sont dérivés.
- **CX1-96 et autres horizons.** En H1 Huber, CX1-96 perd 1,44 point (intervalle descriptif −2,77 à −0,03). En H1 Joint, le sens bouge à peine, et la petite baisse de l'erreur prix s'accompagne d'une hausse de l'erreur d'amplitude. En journalier Joint, les petits codecs reconstituent parfois mieux l'amplitude mais détériorent la MAE prix ; l'ablation mouvement seule est la plus intéressante à isoler (+0,95 point sur G0b) sans baisse de MAE prix. En minute, pas de signal directionnel net ; le petit gain de MAE de R-G0a Joint reste derrière la persistance.

**Choix de recherche.** Ajouter **R-G1 et R-G2 en H1** au comparatif à figer, à côté de **CX1-96 initial**, plutôt que remplacer tout le langage par la version relative. Tester un compromis distinct, « CX1 existant + petit bloc de niveaux », seulement si on peut en faire une ablation à capacité identique. Ce compromis n'a pas été entraîné ici. Ne pas traiter la réutilisation de MONITOR comme une validation indépendante.

## Contrôles et archivage

[Tests](tests.txt) : causalité au préfixe, invariance d'un changement d'unité de prix, échelle locale excluant le mouvement courant, masques et signe/zéro. [Empreintes gelées avant entraînement](prerun.sha256) · [Rejeu contrôlé](replay.txt) · [Manifeste](manifest.json). Les poids et les prédictions individuelles restent hors Git ; les références publiques et les scripts permettent de les recalculer.
