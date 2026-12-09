# D1-660 · SYMBOLSCORESWITCH — choisir le canal qui anticipait le mieux le symbole

**52,385 % à J+1 contre 54,521 % pour TWIN** sur 1 826 jours ; écart −2,135 points, intervalle par mois [−4,130 ; −0,196]. 112 corrections et 149 dégradations ; Brier 0,248432 contre 0,247736. Corps fixe 52,741 %, mèche fixe 53,122 %, choix de la veille 52,885 %. Le mérite de choisir un symbole auxiliaire ne se transfère pas ici à la direction du jour suivant.

La mèche est choisie sur 913 des 1 706 jours ajustables (53,52 %). Retarder le choix d'un jour change de canal sur 245 jours et modifie effectivement les frontières sur 213. Le choix dépend uniquement des scores auxiliaires dans sept fenêtres homologues déjà closes avant le début de la nouvelle phrase. Il n'anticipe pas sa durée et n'utilise aucun label de direction pour choisir le ponctuateur. Les 120 jours restants gardent TWIN.

[Protocole](PROTOCOL.md), [agrégats](metrics.json), [outil](../../../research/token_grammar/symbolscoreswitch_d1_660.py). La fixture initiale construisait deux canaux symétriques sous échange ; rectifiée avant fit avec un cas d'égalité distinct. Deux replays ensuite exacts, aucune réserve ouverte. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/symbolscoreswitch_d1_660.py daily660/a`.
