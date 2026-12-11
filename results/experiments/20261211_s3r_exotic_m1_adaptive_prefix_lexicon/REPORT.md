# H1-1317 · Un mot choisit le prochain découpage, pas un gain face à CUT

Sur **43 800 origines** : adaptatif **55,668 %**, fixe **55,639 %**, alternance au nombre de mots **55,606 %**, histogramme **55,642 %**, durée à frontière identique **55,640 %** et CUT **55,714 %**. Delta primaire **−0,046 point**, IC95 % mensuel **[−0,144 ; +0,044]**. 441 décisions changent. La règle réagit bien au mot précédent et dépasse les témoins bruts, mais l’écart est trop faible pour battre le repère.

Le premier mot d’index 2 est présent dans 40 751 fenêtres. L’état est réinitialisé uniquement au début de chaque fenêtre de recherche et persistant à l’intérieur ; ce n’est pas encore une lecture continue à état conservé entre origines. Identité vectorisée vérifiée contre 512 mots. Deux relectures via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/m1_prefix_lexicon_h1_1317.py SORTIE`. Réserve fermée.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).