# D1-412 THERMOGRAPH — faire circuler le signe entre heures de volume comparable

Sur 1 826 jours Bitstamp (2017–21 ; 1 706 ajustables), la double diffusion avec rangs de volume modifie le signal final dans **96,72 %** des fenêtres par rapport au graphe uniforme, mais n'en change le signe que dans **2,52 %**. Les deux passes n'utilisent que les seize bougies closes avec garde de deux heures.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| Graphe pondéré par le volume | 53,199 % | 0,247954 | 229 |
| Graphe à poids égaux | 52,885 % | 0,247915 | 226 |
| Rangs de volume décalés | 53,606 % | 0,247716 | 247 |
| Marges seules | 52,707 % | 0,247774 | 188 |

Écart contre le graphe uniforme : +0,313 point, IC mensuel à 95 % [−0,411 ; +1,032]. Contre TWIN : −1,322 point [−2,761 ; +0,098]. Le témoin à rangs désalignés devance le candidat au point estimé ; rien ne permet d’attribuer un gain à l'alignement volume–prix. Aucun score du prochain symbole.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/thermograph_d1.py). Tests : signal constant conservé, rang uniforme équivalent au graphe de référence, nœud isolé qui résiste davantage à l'influence du voisinage, causalité de la source. Deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/thermograph_d1.py daily412/a
```
