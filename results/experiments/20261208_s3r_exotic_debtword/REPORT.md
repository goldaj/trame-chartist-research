# H1-495 DEBTWORD — clore au retour du solde à zéro

Le premier corps donne le signe du mot. Les suivants créditent ou débitent sa balance en unités de leur propre plage. Le mot se clôt sur annulation ou à six heures ; un fragment en cours à l'origine reste ouvert. Sur 43 800 origines Bitstamp H+1 (2017–21 ; 43 056 ajustables), la règle produit **3,43 mots clos** en moyenne contre **4,37** avec le signe seul et **2,00** en cadence fixe. 76,37 % des fenêtres gardent un fragment en cours, contre 44,84 % en utilisant les signes seuls. Sans même compter le solde continu, les représentations changent dans **87,95 %** des fenêtres face à l'alphabet de signes.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 |
| Solde en proportions | 55,475 % | 0,245646 | 800 |
| Solde en signes | 55,488 % | 0,245646 | 798 |
| Fenêtres fixes | 55,500 % | 0,245642 | 795 |
| Marges seules | 55,477 % | 0,245647 | 813 |

Contre CUT, −0,240 point, IC mensuel à 95 % [−0,357 ; −0,128]. Contre les signes seuls, −0,013 point [−0,056 ; +0,027]. La durée est suffisamment sensible à l'amplitude pour distinguer les grammaires, mais la direction n'y gagne pas. Le prochain symbole n'est pas évalué et G1/G2/CX96 ne sont pas réajustés dans ce test.

[Protocole](PROTOCOL.md), [agrégats et empreintes](metrics.json), [code](../../../research/token_grammar/debtword_h1.py). Deux chemins de même signe séparent les deux découpages ; une modification future n'affecte pas les bougies du token. Deux exécutions identiques à l'octet pour agrégats et prédictions locales, réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/debtword_h1.py exotic495/a
```
