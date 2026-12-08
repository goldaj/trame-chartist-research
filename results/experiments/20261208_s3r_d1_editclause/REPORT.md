# D1-555 EDITCLAUSE — réécrire un mot ne donne pas une meilleure direction

Deux mots de huit heures, avec neuf types corps/mèche. Chez 758 des 1 706 jours ajustables (44,4 %), autoriser insertion et suppression coûte moins que remplacer les symboles heure par heure. Par rapport à une rotation d’une heure, 1 549 signatures et 63 décisions changent. La distance et son économie face à Hamming s’additionnent pour redonner exactement le Hamming déjà présent dans les marges : seulement deux degrés d’information linéaires supplémentaires au plus pour les trois champs.

Sur **1 826 jours**, **54,114 %** de précision équilibrée contre **54,215 %** rotation, **54,232 %** histogrammes, **53,732 %** marges seules et **54,521 %** TWIN. Écart vs marges +0,382 point (IC95 mensuel [−0,464 ; +1,271]), vs TWIN −0,407 (IC95 [−2,025 ; +1,159]). Brier 0,247856 contre 0,247736 TWIN. Pas de gain établi.

Limite : dans le témoin histogrammes, la distance entière ne conserve pas l’ordre, mais l’écart à Hamming et la suppression du dernier symbole ne rendent pas le **vecteur complet** invariant à toute permutation comme le texte préalable le laissait entendre. Les marges communes gardent par ailleurs explicitement Hamming. On publie ce témoin tel qu’exécuté sans le présenter comme une ablation totale de l’ordre, et sans choisir un autre témoin après lecture des scores.

[Protocole préalable](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/editclause_d1.py). Exemple synthétique : décalage d’un mot, coût 2 contre Hamming 8 et distance histogramme 0. Deux replays exacts (métriques et prédictions privées) par `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.editclause_d1 daily555/a`. Réserve fermée.
