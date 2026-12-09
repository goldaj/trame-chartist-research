# H1-808 SCALELEX · Apprendre sur le double tempo, lire au tempo natif
 
Sur le **même BTC et la même cible H+1**, un vocabulaire de signes et retournements est lu à deux résolutions. Les quatre champs diffèrent sur **43 056/43 056 fenêtres ajustées** (au moins un champ non identique à 10⁻¹⁰) malgré l’horloge finale commune. Apprendre en H2 et lire en H1 donne **55,628 %**, presque identique à l’apprentissage H1 seul (**55,635 %**, différence −0,007 point, IC95 % par mois −0,092 à +0,083), sous **CUT 55,714 %**.
 
| Branche | Exactitude équilibrée sur 43 800 h | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | — |
| Appris H2, lu H1 | 55,628 % | 0,245593 | 343 / 382 |
| Appris et lu H1 | 55,635 % | 0,245569 | 452 / 489 |
| Appris et lu H2 | 55,592 % | 0,245611 | 357 / 411 |
| Poids partagés | 55,620 % | 0,245578 | 370 / 413 |
| H2 d’hier, lu H1 | 55,591 % | 0,245603 | 304 / 358 |
 
**Variante or, 9 641 heures appariées.** Transfert H2→H1 : **53,908 %** en BTC/PAXG, **53,898 %** en BTC/USDT, **54,192 %** CUT. Écart or–USDT +0,011 point, IC95 % −0,150 à +0,174. H1 natif 54,035 % en or et 54,011 % en USDT. Aucun gain établi, ni avec le partage ni avec le changement de numéraire. Les deux pas décrivent le même temps d’origine, pas deux jeux indépendants ; aucune donnée PAXG avant son existence, 744 heures non ajustées conservées via CUT dans le score global. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat individuel republié. Réserve fermée ; aucun ordre.
 
[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/scalelex_h1_808.py) : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/scalelex_h1_808.py scale808/a`.
