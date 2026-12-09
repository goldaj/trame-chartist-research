# D1-707 PHASEDICTIONARY · Les mots de six lettres ne se répètent pas à la même heure

**Aucun gain : 53,207 %**, contre **54,521 %** pour TWIN, **53,274 %** au dictionnaire opposé de 12 heures, et **53,325 %** en réordonnant la requête. Dans les 7 304 tranches, **64,58 %** ont au moins un premier glyphe compatible aux sept jours précédents, **2,60 %** ont trois glyphes compatibles et **aucune** ne retrouve son mot entier dans la même tranche UTC. À la phase opposée : 64,46 %, 2,38 % et une seule chaîne entière. Ici, garder la même heure ne rend guère ce langage plus réutilisable.

| Variante | J+1 | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Même phase | 53,207 % | 0,247775 | 98 / 124 |
| Décalage de deux phases | 53,274 % | 0,247740 | 100 / 124 |
| Requête permutée | 53,325 % | 0,247762 | 100 / 123 |
| Marges seules | 53,139 % | 0,247737 | 98 / 125 |

Le dictionnaire de même phase change 37 directions par rapport aux marges. Écart +0,068 point, IC95 % mensuel apparié −0,504 à +0,696 ; contre TWIN −1,314 point, IC95 % −2,938 à +0,194. La couverture lexicale ne constitue pas un score de prévision. Le test ne tranche pas pour une langue plus courte ou un alphabet moins fin ; ne pas choisir une taille après observation puis présenter une mesure sur les mêmes jours comme indépendante.

Quatre tranches de six heures déjà closes, couple corps/mèche en trois valeurs chacun. Pour chaque interrogation, seules les mêmes tranches ou les tranches opposées des sept journées strictement antérieures sont connues du dictionnaire. Collision synthétique à marges égales par permutation et invariance d'une origine à une modification du futur. Les 1 826 jours sont conservés ; 1 706 ajustés et 120 gardent TWIN durant l'initialisation. Réserve 2022–26 intacte.

[Protocole](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/phasedictionary_d1_707.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/phasedictionary_d1_707.py daily707/a`. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ni résultat par jour publié.
