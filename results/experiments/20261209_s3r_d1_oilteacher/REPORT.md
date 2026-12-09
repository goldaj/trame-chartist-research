# D1-716 OILTEACHER · Apprendre sur le pétrole n'aide pas ici

**53,418 %** pour le professeur Brent et **52,456 %** pour le professeur WTI, contre **56,317 %** pour TWIN sur les mêmes 731 jours BTC. Le Brent à vraies étiquettes est sous le témoin Brent dont les étiquettes d'entraînement sont tournées de 47 observations (**54,785 %**). Construire un décodeur sur un corpus non crypto puis le transférer tel quel ne fournit pas de gain dans ce test.

| Corpus du décodeur → BTC | J+1 apparié | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | 56,317 % | 0,246579 | — |
| Brent spot | 53,418 % | 0,248006 | 59 / 77 |
| WTI spot | 52,456 % | 0,247521 | 75 / 103 |
| Moyenne Brent/WTI | 53,136 % | 0,247648 | 64 / 86 |
| BTC, calendrier quotidien | 54,818 % | 0,246944 | 60 / 69 |
| BTC, horloge d'apprentissage du pétrole | 54,622 % | 0,246940 | 58 / 67 |
| Brent, vraie grammaire et labels décalés | 54,785 % | 0,246476 | 33 / 45 |

Écart Brent contre TWIN −2,899 points, IC95 % par mois **−6,124 à +0,461**, pas de conclusion universelle sur le transfert. L'horloge du corpus est un facteur : 17 cotations de pétrole couvrent **23 jours calendaires** en médiane, contre 16 jours d'écart entre 17 clôtures BTC consécutives. Le témoin BTC entraîné sur le calendrier pétrole n'améliore pas le témoin BTC indépendant de l'horloge. Les deux sens Brent–BTC et WTI–BTC concordent respectivement **50,26 %** et **49,91 %** sur les 569 dates d'apprentissage appariées. Ce dernier chiffre décrit des dates de registre, pas des marques simultanées ; aucun accrochage de prix par heure n'est supposé.

Sources : EIA via FRED, [Brent spot](https://fred.stlouisfed.org/series/DCOILBRENTEU) et [WTI spot](https://fred.stlouisfed.org/series/DCOILWTICO), fichiers locaux empreintés ; aucun prix pétrole à la prévision, pas de contrat à terme et pas de millésime d'annonce reconstitué. Les dates d'observation pétrole d'apprentissage sont toutes antérieures au 1er décembre 2019, avec au moins 31 jours avant test. Les modèles restent fixes sur 2020–21. Normalisation relative, contrôles d'échelle et strict antécédent historique. 1 826 dates au total, TWIN hors des 731 dates ajustées, réserve 2022–26 fermée. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat par jour publié.

[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/oilteacher_d1_716.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/oilteacher_d1_716.py daily716/a`.
