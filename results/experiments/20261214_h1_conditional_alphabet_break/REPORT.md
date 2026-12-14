# L’alphabet conditionnel H+1 ferme plus souvent, sans gain de direction

| Bras | TRAIN long → 2020 | TRAIN long → 2021 | TRAIN 2020 → 2021 |
|---|---:|---:|---:|
| CUT | 56,819 % | 53,813 % | 53,813 % |
| Innovation conditionnelle | 56,764 % | 53,778 % | 53,688 % |
| Innovation marginale aux mêmes fronts | 56,752 % | 53,778 % | 53,688 % |
| Lettre brute aux mêmes fronts | 56,752 % | 53,778 % | 53,688 % |
| Transitions d’apprentissage inversées | 56,843 % | 53,745 % | 53,521 % |
| Lettre marginalement nouvelle, sans condition | 56,865 % | 53,859 % | 53,754 % |

8 760 puis 8 759 origines horaires communes. En 2021, l’alphabet conditionnel ferme **4 940** fois contre **370** pour la nouveauté marginale. Le contenu centré conditionnel fait 28 réparations / 31 dégradations au pli long, avec borne basse **−0,161 point**. À mêmes fronts, ni le centrage ni la lettre brute départagent le score au millième de point. L’horloge marginale a un petit écart favorable en 2021 au pli long mais pas au court ; elle n’étaye pas l’effet de l’alphabet dynamique.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py KRAKEN_BTC_60 CUT_NPZ`. Inputs vérifiés et antérieurs à 2022, aucun accès réserve ni sortie par origine.