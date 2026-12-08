# D1-478 TRIPLEQUOTE

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/triplequote_d1.py). Le cache 2021 de [PERPDISTANCE](../20261207_s3r_exotic_perpdistance/REPORT.md) fournit le mark et l'indice ; le cache Binance spot apporte la troisième série, ni cotation de carnet ni transaction du perpétuel. Cette piste ne résout pas la qualification des archives 2020 de MARKBASIS. Les 36 archives ZIP concordent avec leurs CHECKSUM. Quatre barres spot à fin non standard exclues après échec du premier contrôle strict, avant tout ajustement ; aucun comblement ni changement des seuils. Les mesures conservent le nombre de exclusions et les trois empreintes par mois.

8 622 heures communes, 358 fenêtres à douze heures complètes, 240 jours ajustables (cibles à partir du 1er mai 2021), autres jours au repli TWIN. La fixture préserve les fréquences et brise la relation des deux signes ; une observation au-delà de la frontière laisse le token inchangé. La rotation change 154 mots et 11 décisions ; 8 décisions changent contre les marges, à score identique.

Précision équilibrée sur les mêmes 240 jours : **52,104 %**, marges 52,104 %, rotation 51,691 %, TWIN **56,209 %**. Delta sur TWIN −4,104 points, IC95 % par mois [−8,252 ; +0,304] point. Sur les 1 826 jours, **53,894 % contre 54,521 %** pour TWIN. Brier sur le support 0,251364 contre 0,250670. Pas de gain établi ; une seule année de support après amorçage ne valide pas la piste.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.triplequote_d1 daily478/a`. Deux exécutions, mesures et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
