# H1-662 SHUTTLEWARP — traduire entre corps et mèches en décalant une lettre

Le décodeur avec alignement déformable atteint **55,686 %**, contre **55,700 %** pour l’alignement diagonal, **55,700 %** pour les seules marges, **55,638 %** pour la voix permutée et **55,714 % CUT**. Face au diagonal, −0,015 point, IC mensuel [−0,091 ; +0,068] ; face à CUT, −0,029 point [−0,120 ; +0,064]. Le Brier du candidat est 0,245636, légèrement moins bon que les marges (0,245625). Pas de gain établi.

Un pas non diagonal est retenu dans 38 039 des 43 056 fenêtres ajustées (88,3 %), mais 252 décisions changent face au diagonal, et le décalage signé moyen vaut −0,019 h sur les appariements, proche de zéro. Ni causalité économique, ni anticipation supposée sur une bougie encore ouverte. La programmation dynamique est vérifiée contre tous les 729 couples de trois lettres ternaires, et la fixture d’impulsions décalées confirme que coût et orientation sont distincts.

Deux replays CPU exacts : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/shuttlewarp_h1.py exotic662/a`. [Protocole](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/shuttlewarp_h1.py). Réserve fermée.
