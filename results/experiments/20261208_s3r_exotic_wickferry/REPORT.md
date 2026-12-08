# H1-503 WICKFERRY — les masses de corps et de mèches divergent sans gain

Mesurer pour chaque sens la différence cumulée des masses de corps et de mèches, chacune ramenée à un total de 1. Sur 43 800 origines (43 056 ajustables), la masse manque dans 0,028 % des fenêtres pour le sens baissier et jamais pour le sens haussier. Les distances absolues moyennes valent 16,54 % et 17,95 % de la fenêtre sur les deux sens ; le déplacement signé moyen est proche de zéro. Tourner les mèches en gardant la valeur terminale change le token dans toutes les fenêtres ajustables.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 |
| Alignement observé | 55,497 % | 0,245604 | 772 |
| Mèches tournées | 55,501 % | 0,245599 | 786 |
| Marges seules | 55,561 % | 0,245626 | 692 |

Écart face à CUT −0,217 point, IC mensuel à 95 % [−0,329 ; −0,106]. Face aux mèches tournées −0,004 point [−0,062 ; +0,055]. Même le Brier plus bas que CUT est devancé par le témoin : pas de preuve que le timing corps–mèches apporte un signal prédictif. Le prochain symbole n'est pas testé.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/wickferry_h1.py). Tests : pics décalés, inversion des canaux, multiplication des masses et causalité. Deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/wickferry_h1.py exotic503/a
```
