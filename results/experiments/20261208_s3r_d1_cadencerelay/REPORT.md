# D1-415 CADENCERELAY — réponse à un accent dans quatre mesures

Chaque groupe de quatre heures choisit son accent au maximum de volume, puis lit le mouvement restant dans le groupe. Sur les 1 706 fenêtres ajustables sur 1 826 jours, les accents occupent les quatre positions à **26,63 %, 22,45 %, 26,35 % et 24,58 %**. Décaler les positions entre mesures change le mot dans **95,55 %** des fenêtres, en conservant l'histogramme de positions.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| Accent de volume | 52,495 % | 0,247702 | 259 |
| Accent fixe (2e heure) | 53,207 % | 0,247870 | 257 |
| Accents déplacés entre mesures | 52,334 % | 0,247967 | 254 |
| Marges seules | 52,707 % | 0,247774 | 188 |

Écart face à TWIN : −2,026 points, IC mensuel à 95 % [−4,158 ; +0,053]. Face aux accents déplacés : +0,161 point [−1,804 ; +2,185]. La légère baisse descriptive du Brier n'établit pas de gain de direction ; pas de score du prochain symbole.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/cadencerelay_d1.py). Une permutation des volumes sur la même forme inverse le signe du produit accent–réponse sur fixture. Causalité de la source vérifiée, deux exécutions identiques à l'octet pour agrégats et vecteurs locaux, réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/cadencerelay_d1.py daily415/a
```
