# D1-858 · CHORDTRI sur marché

Trois cordes relient les deux premières occurrences de chaque classe de rendement H2. On ferme le mot lorsqu’elles se croisent deux à deux. La fixture distingue ABCABC d’ABACBC malgré les mêmes marges et extrémités. Sur **1 826 dates** 2017–21, **45 mots** ferment (2,46 % ; 16,18 h en moyenne dans le jour clos). Seulement 42 fermetures TRAIN long, 17 court ; avec le minimum de 40, le court ne crée aucune correction. Après permutation, 30 émissions TRAIN long, donc ce témoin se replie aussi sur TWIN et n’est pas une comparaison entre modèles ajustés à nombre égal.

| Variante | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| CHORDTRI, TRAIN long | 54,393 % |
| Même fermeture, durée seule | 54,571 % |
| Fermeture fixe à 12 h, même format | 52,902 % |

CHORDTRI change 18 choix. Δ contre TWIN −0,127 point (IC apparié [−0,643 ; +0,368]) ; Brier 0,247964 contre 0,247736. La rareté empêche d’attribuer un avantage à la frontière ou au contenu ; ne pas élargir les seuils sur ce lot. Précision équilibrée sur la cohorte entière, sans abstention et sans confirmation indépendante.

[Protocole avant fit](PROTOCOL.md) · [Code](../../../research/token_grammar/chordtri_d1_858.py) · [Agrégats](metrics.json). Réserve fermée. Deux relectures CPU identiques : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/chordtri_d1_858.py out/chordtri`.
