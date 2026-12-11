# H1-1136 — Bande de chemins presque optimaux

Énumération de 9 801 mots ternaires de 4–8 caractères : pour chacun, même classe de coût arrondie, même nombre de passages obligés et même nombre de chemins de la bande avec −0,01, 0 et +0,01 sur les sauts longs. La demi-unité de marge préserve donc la définition sur toute la fenêtre. Fixture positive et invariance au suffixe validées. Deux relectures CPU identiques.

**9 307 clôtures** sur 43 800 origines, **3 910 fenêtres de huit heures disjointes**. TRAIN principal : 6 823 clôtures / 3 010 disjointes. Précision équilibrée **55,669 %**, contre **55,714 % CUT** (IC apparié [−0,124 ; +0,025] point), **55,671 % durée**, 55,669 % masque et 55,709 % histogramme. Le témoin sans désaccord ferme partout et retrouve exactement le score de l’histogramme. Brier 0,245652 contre 0,245642 CUT ; TRAIN étendu à 2012 : 55,582 %. La marge rend la frontière robuste à cette perturbation mais n’apporte pas de meilleur signal de direction.

Rejeu : `PYTHONPATH=. python research/token_grammar/visible_band_h1_1136.py /tmp/trame-h1-1136`. Sorties individuelles privées ; réserve fermée.
