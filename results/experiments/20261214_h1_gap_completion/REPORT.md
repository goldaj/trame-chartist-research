# H+1 · Remplir les niveaux sautés ferme moins souvent lorsque l’activité change

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

| Fit | Test | CUT | Remplissage strict | Réparées / ajoutées | Quantile 5 % du delta |
|---|---|---:|---:|---:|---:|
| 2017–19 | 2020, 8 760 h | 56,819 % | 56,727 % | 24 / 32 | −0,265 pt |
| 2017–19 | 2021, 8 759 h | 53,813 % | 53,721 % | 15 / 23 | −0,181 pt |
| 2020 | 2021, 8 759 h | 53,813 % | 53,825 % | 4 / 3 | −0,045 pt |

Seuils TRAIN longs : **7 887 → 8 556** sauts activés mais **1 583 → 978** remplissages, soit **20,07 % → 11,43 %** des activations. Le signe du dernier niveau diffère du saut initial 1 169 puis 713 fois à front égal. Le premier contact et le retour au bord sont des fronts différents ; en 2020 leurs petits gains ont une borne basse négative, et se perdent en 2021. Aucun signal transféré. Suite possible : normaliser les classes par une distribution passée à horloge causale, puis tester d’abord la stabilité du rapport fermetures/activations avant d’entraîner.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP_M1 CUT_pre2022.npz` (empreintes dans le code). Aucun cours ni prévision unitaire publiée ni réserve ouverte.