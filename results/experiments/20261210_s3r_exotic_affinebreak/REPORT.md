# H1-938 · AFFINEBREAKH : une bougie invalide le lexique affine
Une table à deux entrées est affine sur les bits exactement quand le XOR de ses quatre réponses vaut zéro : pour une loi affine les constantes et les deux coefficients contribuent chacun un nombre pair de fois ; réciproquement les trois premières réponses déterminent les coefficients et la quatrième est alors imposée. La coupe intervient quand les quatre combinaisons jusqu'alors compatibles avec un dictionnaire déterministe imposent un XOR impair. Si un même contexte a déjà reçu deux réponses, la fenêtre ne produit pas ce mot. Ce n'est pas une grammaire de chevauchement de prix.

| Variante | Précision équilibrée sur les mêmes 43 800 origines |
|---|---:|
| CUT | 55,714 % |
| Parité impaire, entraînement 2013–16 (principale) | 55,726 % |
| Parité impaire, entraînement 2015–16 (secondaire) | 55,737 % |
| Mêmes frontières, contenu masqué (long) | 55,710 % |
| Table complète, toute parité (long) | 55,698 % |
| Mèche retardée, parité impaire (long) | 55,663 % |

La principale ferme **3 974** fenêtres, soit **9,07 %**, et modifie 85 décisions (45 corrections, 40 dégradations). Différence à CUT : **+0,012 point**, IC 95 % apparié par mois **[−0,034 ; +0,056] point**. Brier 0,245635 contre 0,245642 ; pas de gain établi. Les chiffres du TRAIN court sont exploratoires, pas une sélection.

Les fixtures vérifient la séparation affine/non affine, l'abandon après contradiction, le masque et l'invariance de l'émission après clôture. Scores et prévisions des deux relectures sont identiques octet pour octet ; seules les statistiques agrégées sont publiées. Préserve le décalage d'entrée t−3 h, l'embargo de 20 h, la limite de lecture et les références H1. Réserve 2022–26 fermée ; aucun résultat confirmatoire ou de rentabilité. Voir [protocole](PROTOCOL.md) et [métriques](metrics.json) pour les empreintes.

Reproduction (dépôt préparé, données et référence H1 épinglées selon TRISCOPE) :
```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=.
timeout 60 python research/token_grammar/affinebreak_h1_938.py out/affinebreak-a
timeout 60 python research/token_grammar/affinebreak_h1_938.py out/affinebreak-b
cmp out/affinebreak-a/metrics.json out/affinebreak-b/metrics.json
cmp out/affinebreak-a/private_predictions.npz out/affinebreak-b/private_predictions.npz
```
