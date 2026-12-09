# D1-722 PHASERESET · Autoriser une alternance à repartir à contretemps
 
La grammaire apprend à **découper**, pas à ajouter un indicateur. Elle compare un jour horaire passé à une charpente « hausse, baisse » et autorise une seule inversion de phase. Par rapport à une alternance unique, elle réduit de **9,11 points** la part d’emplacements qui ne correspondent pas au motif (coupe fixe **3,30**, ordre permuté **8,13**). La coupe optimale réduit strictement l’écart dans **1 327 des 1 706 jours ajustés (77,78 %)**. Le gain déjà visible sur ordre permuté montre qu’une grande partie vient de la flexibilité, pas nécessairement d’une structure propre au marché.
 
| Lecture | Exactitude équilibrée sur 1 826 jours | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Phase libre, une coupe | 53,826 % | 0,247674 | 28 / 40 |
| Coupe fixe | 53,953 % | 0,247664 | 47 / 57 |
| Phase continue | 54,114 % | 0,247742 | 6 / 13 |
| Ordre permuté | 53,732 % | 0,247875 | 20 / 34 |
 
L’écart à TWIN est de −0,695 point, IC95 % par mois −1,772 à +0,292. **Variante or, 358 mêmes jours : 54,503 % en BTC/PAXG, 53,422 % en BTC/USDT, TWIN 56,217 %.** 154 positions de coupe (43,02 %) diffèrent, y compris les passages d’absence de coupe à une coupe. +1,080 point face au témoin USDT, IC95 % −2,149 à +4,280 : résultat exploratoire sans gain établi. Toujours la direction du BTC/USD comme cible ; aucun PAXG avant son existence. Les 120 jours hors ajustement restent dans le score global via TWIN. Deux sorties métriques et deux archives privées identiques octet pour octet ; réserve fermée, aucun ordre.
 
[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/phasereset_d1_722.py) : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/phasereset_d1_722.py phase722/a`.
