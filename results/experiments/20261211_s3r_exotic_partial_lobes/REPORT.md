# H1-1144 — Compensation partielle des lobes

Fixture à rapport 2:1 reproduite ; deux relectures CPU identiques. **75 clôtures**, dont 9 nouvelles par rapport aux lobes exacts. Sur ces 75, 62 fenêtres de dix heures sont disjointes. TRAIN principal : **44 motifs, mais 31 fenêtres disjointes** ; l’ajustement passe le seuil nominal de 40 sans être riche en exemples indépendants.

Précision équilibrée **55,717547 %** vs **55,714272 % CUT**, soit +0,00327 point (IC apparié [−0,091 ; +0,099] point), exactement la même que le résidu masqué et la durée seule. Le retour neutre fait 55,720 % brut, Brier légèrement moins bon que CUT dans les deux cas. Avec 2012, le score baisse à 55,335 %. L’élargissement n’apporte pas de meilleur signal de direction ; pas de nouveau seuil sur ce lot.

Rejeu : `PYTHONPATH=. python research/token_grammar/partial_lobes_h1_1144.py /tmp/trame-h1-1144`. Sorties individuelles privées ; réserve fermée.
