# H1-587 · SPECTRALBUDGET
Même grammaire à douze champs en entrée ; le décodeur utilise huit ou soixante-quatre projections cosinus et quatre ou vingt-quatre pas d'optimisation, sans sélection de checkpoint.
- 8 projections : **55,734 %** à 4 pas, **55,661 %** à 24 pas.
- 64 projections : **55,743 %** à 4 pas, **55,663 %** à 24 pas et **55,654 %** à l'optimum exact.
- Témoin linéaire 55,678 % ; **CUT 55,714 %**.
Sur 43 800 origines, augmenter la largeur n'améliore pas de manière convaincante et prolonger l'entraînement n'améliore pas la direction dans cet essai. À 64 projections, prolonger le calcul change 301 décisions, dégrade la précision équilibrée de 0,080 point (IC95 mensuel non corrigé [−0,143 ; −0,019] face à 4 pas) et améliore légèrement Brier de 0,245576 à 0,245568. La perte d'entraînement et le nombre de signes justes ne sont pas la même chose.
Un replay complet de la matrice : 3,05 s écoulées, 2,74 s CPU utilisateur +0,30 s système (un thread). Deux replays exacts. [Protocole](PROTOCOL.md), [mesures et empreintes](metrics.json). Réserve fermée ; aucun ordre.