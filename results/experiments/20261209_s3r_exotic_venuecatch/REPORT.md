# H1-775 · VENUECATCH

La règle [D1-556](../20261208_s3r_d1_venueecho/REPORT.md) est transférée à H+1. Sur 15 rendements horaires alignés, un désaccord suivi d'un accord prend le nom de la place dont le signe a persisté. Les 33 372 occurrences dans les fenêtres ajustées (qui se chevauchent) se répartissent en Bitstamp −/+: 8 024 / 7 963 ; Binance −/+: 8 035 / 9 350. 21 022 fenêtres ajustées contiennent une résolution. Rien de cela n'établit quelle place mène causalement l'autre.

| Variante | Sur les 43 800 origines | Sur les 36 639 origines ajustées |
|---|---:|---:|
| CUT | 55,714 % | 56,154 % |
| Marges seules | 55,654 % | 56,082 % |
| Écho typé par place | 55,657 % | 56,085 % |
| Écho sans identité de la place | 55,636 % | 56,060 % |
| Fenêtre lue à rebours | 55,641 % | 56,066 % |

Le typage change 17 décisions face au témoin symétrique (et améliore +0,025 point sur support commun ; borne corrigée +0,0055 point), mais seulement 13 face aux marges. Écart de +0,003 point contre les marges, IC 95 % [−0,016 ; +0,020] ; contre CUT −0,069 point sur support commun, IC [−0,180 ; +0,048] et 252 corrections contre 277 dégradations sur l'ensemble. Ce petit écart entre témoins ne valide donc pas la règle comme amélioration. Brier du candidat sur support commun 0,2451214 contre CUT 0,2451577, et 0,2451213 pour les marges seules.

37 674 fenêtres appariées avant contrainte d'entraînement ; repli CUT ailleurs, une seule cible Bitstamp. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/venuecatch_h1.py) · [Métriques et empreintes](metrics.json). Deux relectures CPU identiques (`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.venuecatch_h1 exotic775/a`, puis `b`). Fixtures de résolution et invariance au futur vérifiées. Pas de publication des cours ni de prédictions unitaires. Réserve fermée.
