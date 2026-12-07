# H1-419 GRAMMARSHIFT — les tokens précédents peuvent piloter la coupe

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/grammarshift_h1.py) · [Agrégats](metrics.json)

Le dernier contexte de tokens fermés choisit **avant** l'ouverture du fragment suivant entre rupture et répétition. Un trou vide la mémoire de routage. La règle engagée ne change pas avant fermeture. La fixture voit bien deux fragments positifs choisir la rupture, le témoin ne lit pas leurs signes et le futur modifié ne change aucune émission passée.

| Bras sur 43 800 origines | Précision directionnelle équilibrée |
|---|---:|
| CUT | 55,714 % |
| Rupture seule | 55,735 % brut, non confirmé |
| Fixe 3 h | 55,664 % |
| Bascule par tokens précédents | 55,629 % |
| Répétition seule | 55,623 % |
| Alternance sans les signes | 55,612 % |

Bascule moins alternance : +0,017 point (IC95 mensuel [−0,127 ; +0,165]), **1 102 décisions différentes**. Moins CUT : −0,085 point (IC [−0,220 ; +0,051]), 453 décisions réparées et 489 dégradées. Perte logarithmique 0,987315 bit/origine contre 0,987349 CUT et 0,987301 alternance. Le routage fonctionne, mais n'ajoute pas de gain établi.

La bascule choisit la rupture sur 46,38 % des fragments clos, contre 50,00 % pour l'alternance ; les mots couvrent 11,00 h contre 10,95 h. La fréquence et la durée sont proches, sans être exactement appariées. Ne pas réoptimiser la règle sur le lot. Étendre séparément aux grammaires emboîtées (événement parent ouvrant une lecture fine) et concurrentes (deux grammaires qui partagent leur désaccord), avec témoins à coût égal.

Bitstamp 2017–21, 43 056 origines ajustées, 20 h embargo, 720 TRAIN minimum, 2 000 rééchantillonnages mensuels (seed 20261207), deux répétitions exactes et réserve fermée. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/grammarshift_h1.py exotic419/a`.
