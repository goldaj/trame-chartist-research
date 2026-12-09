# H1-830 · XAUBROKERCLOCK — un proxy or disponible avant PAXG, mais pas 24 h/24

Le [catalogue](https://github.com/goldaj/market-data-library/blob/main/docs/GOLD_H1_DERIVED_FROM_M1.md) identifie un proxy **bid XAU/USD Dukascopy** à la résolution H1. La [release du catalogue](https://github.com/goldaj/market-data-library/releases/tag/xauusd-dukascopy-H1-from-M1-2010-2025) donne une archive de 4 927 958 octets, SHA-256 `19d5eaeb1a938953021bd010330c5e8bb214e77eca68f2086578f503a8f0f731`. Les métadonnées sont vérifiées ; le binaire n’a pas été téléchargé dans cet audit et son contenu n’est pas attesté. À la place, trois mois entièrement vérifiés dans le miroir minute épinglé par le [catalogue M1](https://github.com/goldaj/market-data-library/blob/main/docs/GOLD_M1_PINNED_SOURCE.md). C’est un proxy de cotation, ni PAXG ni transaction d'or physique.

| Extrait UTC | Heures exactes de 60 min | Mouvement dans les 5 dernières minutes | Série de 5 heures avec ce critère | Série de 12 h et une heure additionnelle de prudence |
|---|---:|---:|---:|---:|
| Janv. 2013 | 744 | 502 (67,47 %) | 413 | 237 |
| Oct. 2016 | 744 | 485 (65,19 %) | 399 | 231 |
| Sept. 2020 | 720 | 501 (69,58 %) | 411 | 235 |

**Les 312 heures du samedi sont plates** dans ces trois mois, malgré une grille minute intégralement remplie. Sur le total, la présence de mouvement à moins de 5 min avant la clôture ne rend admissibles que **67,39 %** des heures par ce test de fraîcheur. Une chaîne de 12 h avec la marge additionnelle en garde **31,84 %**. Ces proportions portent sur trois mois choisis, pas le corpus complet. Un mouvement récent est un proxy, pas un horodatage de dernière cotation ni un droit d’exécution. Une heure indexée à l’ouverture ne peut servir qu’une fois close. Pour un ratio intrabarre, former le quotient à partir de clôtures BTC et or synchrones ; diviser leurs hauts ou bas indépendants ne reconstruit pas les mèches de BTC/or.

Les [conditions générales Dukascopy](https://www.dukascopy.com/swiss/english/legal-pages/terms-of-use/) ne donnent pas un droit de redistribution par défaut ; l’[export officiel](https://www.dukascopy.com/api/data/get/historical-data-export) distingue bid et ask. Audit personnel de trois morceaux, aucun prix republié, aucun fit BTC, aucune valeur 2022–26. Prochaine étape : établir l’accès au fichier pré-2022, puis comparer un token sur BTC/USD et BTC/or aux mêmes heures et avec un témoin de calendrier seul, sans substituer ce bid au PAXG.

[Protocole](PROTOCOL.md), [repli déclaré avant lecture](FALLBACK.md), [code de vérification](../../../research/token_grammar/xaubrokerclock_h1_830.py), [agrégats et empreintes des trois fichiers](metrics.json). Deux extractions exactes : `python research/token_grammar/xaubrokerclock_h1_830.py dossier`.
