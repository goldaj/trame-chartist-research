# H+1 · L’écho ordinal n’améliore pas CUT à front identique

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

| TRAIN | Test | Heures | CUT | Écho | Dernier triplet | Somme | Écho par carré signé | Borne basse écho − CUT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| long (10725 émissions) | 2020 | 8760 | 56.819 % | 56.610 % | 56.654 % | 56.907 % | 56.538 % | -0.401 pt |
| long (10725 émissions) | 2021 | 8759 | 53.813 % | 53.778 % | 53.768 % | 53.755 % | 53.846 % | -0.260 pt |
| near (3527 émissions) | 2021 | 8759 | 53.813 % | 53.560 % | 53.711 % | 53.733 % | 53.367 % | -0.396 pt |

L’écho strict active 3 527 tokens en 2020 et 3 657 en 2021. Avec le TRAIN long, il corrige 39 décisions et en dégrade 57 en 2020, puis 66/69 en 2021. La somme présente un faible avantage ponctuel en 2020 mais sa borne reste négative et elle ne se transfère pas. Les carrés signés changent 282 puis 302 polarités à front inchangé ; ni cette transformation ni l’écho brut ne présentent de gain robuste. Le petit avantage de Brier de certains bras en 2021 ne démontre pas une meilleure direction.

Les références sont locales à la cohorte, pas la référence CUT globale. Le [témoin combinatoire](../20261214_gram_ordinal_echo_rank_null/REPORT.md) explique pourquoi une fréquence d’émission autour de 41 % n’est pas à elle seule une preuve ; cet essai séparé examine l’utilité prédictive avec front et dates identiques. Ne pas promouvoir. Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_MINUTES CUT54.npz`. Aucun prix, prévision individuelle, accès à la réserve ni ordre.
