# D1-691 · MIRRORCITATION

Traduire un motif horaire à trois lettres en renversant hausse et baisse a bien changé la représentation. Sur 1 706 jours ajustables, un précédent exact est présent dans 1 495 fenêtres et un reflet dans 1 528. Le reflet est le rappel le plus récent dans 858 fenêtres (50,29 %). Ces rappels sont internes aux 24 clôtures connues ; leur continuation précède intégralement le motif final. La direction J+1 est évaluée sur 1 826 jours, repli TWIN ailleurs.

| Variante | Exactitude équilibrée | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 / 0 |
| Socle (rappel exact et âges) | 52,122 % | 0,248552 | 145 / 187 |
| Suite du rappel réorientée | 51,860 % | 0,248845 | 154 / 200 |
| Même rappel sans réorientation | 52,029 % | 0,248546 | 151 / 194 |
| Prédécesseur réorienté | 51,665 % | 0,248768 | 146 / 197 |

La réorientation change 159 décisions face au témoin sans inversion mais ne l'améliore pas : −0,169 point, IC mensuel 95 % [−1,423 ; +1,097]. Contre TWIN : −2,661 points [−4,454 ; −0,847], borne corrigée −4,792. Un dictionnaire mieux couvert n'implique pas que la continuation soit pertinente pour un horizon quotidien.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/mirrorcitation_d1.py) · [Métriques et empreintes](metrics.json). Deux relectures CPU identiques (0,63 et 0,53 s). Depuis la racine du poste de recherche : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.mirrorcitation_d1 daily691/a`, puis `b`. Fixtures de préfixe et de reflet vérifiées, prédictions individuelles privées, réserve fermée.
