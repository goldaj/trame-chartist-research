# D1-1216 · Le dictionnaire adaptatif ne dépasse pas le fixe

Sur les **1 826 jours**, adaptatif **52,606 %**, TWIN **54,521 %**, fixe **53,580 %**, alternance au nombre de mots **53,063 %**, histogramme **53,047 %**, date seule **52,529 %**. Delta primaire **−1,915 point**, IC95 % mensuel **[−3,698 ; +0,121]**. 305 décisions changent et le mot d’index 2 apparaît sur 1 689 origines. L’avantage brut observé face au fixe à H+1 n’est pas reproduit à J+1.

État initial par fenêtre, aucune révision du mot ouvert. Précontrôle UTC, douze tranches de six heures jusqu’à t−2d, comparaison aux 512 mots synthétiques. Deux relectures via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/h1_sixhour_prefix_lexicon_d1_1216.py SORTIE`. Même grammaire que H1-1317. Réserve fermée.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).