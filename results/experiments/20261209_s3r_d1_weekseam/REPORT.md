# D1-661 · WEEKSEAM — l'entrée et la sortie du weekend ne suffisent pas

**53,758 % à J+1 contre 54,521 % pour TWIN**, 1 826 jours ; écart −0,763 point, intervalle par mois [−2,838 ; +1,449]. 163 corrections, 177 dégradations ; Brier 0,247761 contre 0,247736. Socle avec calendrier 53,682 %, interaction décalée de deux jours 53,673 %. Les écarts appariés recouvrent zéro.

Les 1 706 jours ajustables se répartissent en 975 jours stables de semaine, 244 sorties de weekend, 243 entrées et 244 jours stables de weekend. La classe se déduit des dates UTC à l'origine et ne représente ni les jours fériés ni l'heure effective d'un marché traditionnel. Le calendrier seul est identique dans les bras ; seule son interaction avec la forme en fin de fenêtre est décalée dans le témoin.

[Protocole](PROTOCOL.md), [agrégats](metrics.json), [outil](../../../research/token_grammar/weekseam_d1_661.py). Fixtures d'alignement UTC et stabilité au futur ; deux replays exacts. Aucune réserve ni trading. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/weekseam_d1_661.py daily661/a`.
