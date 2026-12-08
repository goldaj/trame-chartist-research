# D1-630 TRANSFERLEX : transfert auxiliaire descriptif, pas de signal J+1

| Modèle | Exactitude symbole prédit | Bits/symbole | Exactitude équilibrée J+1 | Brier J+1 |
|---|---:|---:|---:|---:|
| Corps + mèche, ordre conservé | 48,04 % | 1,39838 | 52,826 % | 0,247603 |
| Corps seul | 47,74 % | 1,39826 | 52,962 % | 0,247614 |
| Corps + mèche, ordre désaligné | 47,05 % | 1,40179 | 52,987 % | 0,247671 |
| Fréquences de classes | 46,63 % | 1,40323 | 52,996 % | 0,247580 |
| Marges seules | — | — | 53,597 % | 0,247772 |
| TWIN | — | — | 54,521 % | 0,247736 |

**Le mot ordonné trouve descriptivement mieux la classe du corps horaire suivant, mais la mèche ne réduit pas la perte logarithmique par rapport au corps seul.** Sur 6 824 symboles et 1 706 jours ajustables, ce transfert préfixe → suffixe ne donne aucun gain de direction quotidienne : −1,695 point vs TWIN, IC 95 % apparié [−3,310 ; −0,112]. 106 corrections pour 135 dégradations. L'unigramme a le meilleur Brier descriptif. Le test auxiliaire ne prédit pas le jour suivant ; il étudie la syntaxe des bougies déjà closes à l'origine quotidienne.

[Protocole](PROTOCOL.md) gelé avant calcul (`2ee631bcca3f0aadbc582e6c395d22cb5db0796b`), [code](../../../research/token_grammar/transferlex_d1.py), [métriques](metrics.json), [axe en parallèle](../../../research/token_grammar/META_LAB_20261208.md). G1/G2/CX96 non rejoués dans cette intervention marginale. Corpus H1 épinglé, décodeur D1 identique, 1 826 jours. Fixture cycle ternaire appris et mutation suffixe/évaluation sans effet sur les coefficients. Commande depuis le corpus épinglé : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/transferlex_d1.py OUT`. Deux exécutions CPU 5,99 s et 5,87 s, métriques et archive privée identiques octet pour octet. Réserve 2022–26 fermée.
