# H1-1143 — Deux lobes opposés à aire totale nulle

Énumération DFS exacte reproduite (1 664 clôtures synthétiques). Deux relectures CPU identiques. **66 clôtures** sur 43 800 origines, **54 fenêtres disjointes** ; 36 motifs TRAIN principal, 20 en TRAIN court et 39 en remontant à 2012. Le seuil gelé de 40 n’est atteint pour aucun TRAIN, donc **aucun ajustement du candidat** et le score apparent 55,714 % est uniquement CUT. Retour neutre sans lobe : 583 clôtures, 55,720 % brut, avec Brier moins bon que CUT ; ce micro-écart n’est pas validé. Retour simple : 18 934 clôtures, 55,715 %. La nouvelle frontière a été exécutée sur l’historique ; ne pas la confondre avec un modèle ajusté.

Rejeu : `PYTHONPATH=. python research/token_grammar/cancelled_lobes_h1_1143.py /tmp/trame-h1-1143`. Sorties individuelles privées ; réserve fermée.
