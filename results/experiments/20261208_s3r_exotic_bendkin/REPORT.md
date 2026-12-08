# H1-502 BENDKIN — une courbure à plusieurs tailles, avec ou sans liens de parenté

L'arbre compare le signe de courbure de chaque branche de 8 ou 4 heures à ses deux moitiés. Faire tourner les parents d'une case préserve les fréquences par niveau, mais modifie les traits de syntaxe sur **75,75 %** des fenêtres ajustables. Les produits moyens parent–enfants passent de −0,0171 à +0,0054 pour 8→4 heures et de −0,0159 à +0,0050 pour 4→2 heures. Ce n'est pas un alias des formes originales.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 |
| Liaisons vraies | 55,554 % | 0,245640 | 953 |
| Parents tournés | 55,516 % | 0,245657 | 983 |
| Marges seules | 55,517 % | 0,245647 | 877 |

Sur 43 800 origines (43 056 ajustables), la vraie syntaxe gagne +0,038 point sur les parents tournés, IC mensuel à 95 % [−0,058 ; +0,133], mais perd −0,160 point face à CUT [−0,287 ; −0,027]. La structure se voit dans les tokens, pas dans un gain de prévision établi. Le prochain symbole n'est pas testé.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/bendkin_h1.py). Tests : invariance à une tendance affine en log, liaisons différentes à marges identiques et causalité. Deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/bendkin_h1.py exotic502/a
```
