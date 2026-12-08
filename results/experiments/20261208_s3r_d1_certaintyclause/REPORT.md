# D1-576 CERTAINTYCLAUSE — fermer dès que le vote ne peut plus changer

Le découpage perd en direction : **51,970 %**, contre **53,258 %** pour quatre lettres fixes, **52,249 %** si le mot précédent décide de la durée, **52,274 %** pour une alternance fixe et **54,521 % TWIN**. Delta face à TWIN −2,551 points, IC mensuel [−4,511 ; −0,708]. Face au découpage fixe, −1,288 point [−3,253 ; +0,634]. Le candidat modifie 252 décisions face à quatre lettres, sans amélioration ; Brier 0,247898 contre 0,247736 TWIN.

Sur 1 706 fenêtres ajustables, 1 708 mots ferment à trois lettres sur 6 837 fermetures (25,0 %), contre 1 302/6 836 pour le témoin fondé sur la certitude du mot précédent. La validation exhaustive montre 24 mots sur 81 où la troisième lettre suffit (huit préfixes, chacun avec trois complétions) ; aucune complétion ne renverse le signe. Une certitude **syntaxique** n’est pas une garantie sur la direction suivante. Les fragments restent ouverts sans prédire leur fin et les sorties émises ne sont pas modifiées.

Deux replays CPU exacts : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/certaintyclause_d1.py daily576/a`. [Protocole](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/certaintyclause_d1.py). Réserve fermée.
