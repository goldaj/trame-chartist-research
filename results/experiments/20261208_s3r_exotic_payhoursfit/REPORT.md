# H1-505 PAYHOURSFIT — salaire × heures : micro-écart, loin du seuil

Le premier test après qualification BLS utilise les 48 heures suivant une porte prudente, à **14 h ou 15 h UTC** selon la saison. Les deux éditions explicitement corrigées sont écartées. Sur 43 800 origines, **2 544** sont couvertes et **1 824** ajustables, correspondant à **38 annonces sur 114 jours UTC**. Neuf de ces annonces ont un signe différent entre salaire horaire et produit salaire × durée.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT | 55,7143 % | 0,245642 | 0 |
| Produit hebdomadaire × marge | 55,7417 % | 0,245655 | 28 |
| Produit hebdomadaire, additif | 55,7417 % | 0,245656 | 28 |
| Salaire horaire × marge | 55,7301 % | 0,245655 | 21 |
| Salaire horaire, additif | 55,7323 % | 0,245655 | 22 |
| Produit de l'édition précédente | 55,7393 % | 0,245655 | 21 |
| Horloge + marge sans annonce chiffrée | 55,7256 % | 0,245654 | 21 |

Face à CUT, +0,0274 point, IC mensuel à 95 % [+0,0044 ; +0,0504]. Mais face à l’édition précédente, +0,0023 point [−0,0088 ; +0,0136] et face au salaire horaire avec interaction +0,0116 point [−0,0016 ; +0,0273]. La comparaison au témoin retardé n'établit pas d'apport propre à l'édition courante, le Brier est moins bon que CUT et l'écart rétrospectif est loin de 60 %. Aucun changement du repère de recherche. Il ne s'agit pas d'une surprise par rapport à un consensus.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/payhoursfit_h1.py). Tests : début et fin de la fenêtre autorisée, mutation d'une édition future et des labels hors attribution. Deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/payhoursfit_h1.py exotic505/a
```
