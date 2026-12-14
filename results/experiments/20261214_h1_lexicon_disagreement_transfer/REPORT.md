# Deux lexiques H+1 : le désaccord ne bat pas CUT

| Bras | TRAIN long → 2020 | TRAIN long → 2021 | TRAIN 2020 → 2021 |
|---|---:|---:|---:|
| CUT | 56,819 % | 53,813 % | 53,813 % |
| Désaccord, centré sur lexique refusant | 56,464 % | 53,632 % | 53,412 % |
| Même front, centré sur lexique acceptant | 56,659 % | 53,656 % | 53,582 % |
| Même front, signe brut | 56,476 % | 53,621 % | 53,412 % |
| Désaccord avec parents échangés | 56,488 % | 53,644 % | 53,697 % |
| Au moins un refus | 56,683 % | 53,689 % | 53,581 % |
| Deux refus | 56,787 % | 53,916 % | 53,686 % |

Sur **8 759 origines horaires en 2021**, 6 226 fermetures de désaccord contre 1 932 où les deux lexiques refusent. Le bras principal corrige 69 cas et en abîme 85 (borne inférieure −0,355 point). Le témoin à deux refus gagne +0,102 point au pli long, 25 réparations/16 dégradations et borne descriptive +0,020 point ; il est légèrement sous CUT en 2020 et retombe sous CUT en 2021 après TRAIN récent. C’est une piste exploratoire, pas un effet stable ni indépendant ; aucune promotion ou modification du seuil.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py KRAKEN_BTC_60 CUT_NPZ`. Inputs vérifiés, pas de sortie par origine ni réserve ouverte.