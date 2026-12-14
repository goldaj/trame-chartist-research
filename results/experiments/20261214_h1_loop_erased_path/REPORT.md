# H+1 · À même front, l’aire brute devance l’aire de pile mais sans gain confirmé

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

| Fit et test | CUT | Aire de pile | Aire brute, même front | Aire effacée, même front |
|---|---:|---:|---:|---:|
| Long, 2020 (8 760 h) | 56,819 % | 56,933 % | 56,958 % | 56,866 % |
| Long, 2021 (8 759 h) | 53,813 % | 53,847 % | 53,905 % | 53,870 % |
| Court, 2021 (8 759 h) | 53,813 % | 53,824 % | 53,857 % | 53,859 % |

À fit long, **4 276 / 4 019** fronts. Le signe de l’aire brute diffère de la pile 249/241 fois. L’aire effacée non nulle apparaît 1 022/902 fois, mais le bras change 16/11 décisions (10/6 et 8/3 réparations/dégradations). Quantiles bas du gain de l’aire brute vs CUT : **−0,020 / +0,001 / −0,047 point** ; pour le résidu **−0,022 / +0,011 / −0,069 point**. Les deux gardent un léger écart positif en point, mais une limite à peine au-dessus de zéro sur un pli et pas les autres n’est pas une preuve indépendante. Le retour brut à ses propres fronts ne bat pas CUT ; c’est bien la frontière de pile qui fournit le support testé, pas une justification de la pile comme contenu. Aucun seuil retouché, réserve fermée.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP_M1 CUT_pre2022.npz` (empreintes dans le code). Aucun cours ni prévision unitaire publiée.