# H1-1318 · L’état certain n’ajoute rien sur le suffixe déjà sélectionné

Le décodeur synchronisé obtient **55,654 %** contre **55,714 %** CUT sur **43 800 origines** ; delta **−0,061 point**, IC95 % mensuel **[−0,149 ; +0,031]**. 465 décisions changent. La même lecture redémarrée dans l’état initial à cette date produit **exactement les mêmes 43 800 probabilités**. Le suffixe à durée seule est à 55,650 %, le dictionnaire fixe sur ce suffixe à 55,642 %, et la fenêtre entière forcée à 55,668 %. Le filtre de synchronisation reste une contrainte de lecture, pas un signal supplémentaire établi.

Deux lectures via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/m1_prefix_sync_suffix_h1_1318.py SORTIE`. Vérification de l’égalité exacte réalisée sur les sorties par cas locales. Aucune réserve ni nouvelle grammaire canonique : c’est un témoin de reprise pour le dictionnaire adaptatif H1-1317.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).