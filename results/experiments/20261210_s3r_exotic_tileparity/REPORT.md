# H1-1019 · Pavages à parités opposées

Première fermeture quand un préfixe peut être entièrement tapissé de tuiles palindromiques de longueur 2 ou 3 à la fois avec un nombre pair et impair. La condition d'au moins deux lettres distinctes écarte les mots plats. Ce n'est pas rechercher un parseur unique : on attend un conflit entre classes de parse. Deux parseurs indépendants s'accordent sur les 59 049 mots ternaires. 294 mots ouvrent les deux parités et 1 074 ont au moins deux pavages (4 à 10 lettres) ; l'inversion et l'ajout d'un suffixe ne changent pas la fermeture passée.

| Bras | Coupes / 43 800 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| CUT | — | 55,714 % | 55,714 % |
| Parités opposées | 363 | 55,691 % | 55,573 % |
| Ambiguïté libre | 1 192 | 55,696 % | 55,566 % |
| Ambiguïté libre, même masque | 363 | 55,691 % | 55,571 % |
| Durée sur la coupe | 363 | 55,686 % | 55,573 % |
| Marginales | 0 | 55,686 % | 55,573 % |

Parités opposées contre CUT : −0,024 point, IC95 % par mois [−0,118 ; +0,064]. Le score du bras principal sur le TRAIN long est exactement celui de l’ambiguïté appariée, sans gain robuste au TRAIN court non plus. Test historique exploratoire, réserve 2022–26 fermée. Deux recalculs identiques, aucun prix ou résultat par observation publié. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/tileparity_h1_1019.py /tmp/trame-h1-1019`.
