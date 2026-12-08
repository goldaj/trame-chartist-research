# H1-600 · SUFFIXECHO

Un bigramme terminal sert de clé : quel signe avait suivi son occurrence antérieure la plus proche, avant le suffixe courant ? La fixture garde histogramme, suffixe et âge identiques tout en inversant le successeur. La lettre synthétique n’est pas une preuve de signal de marché.

**55,598 %** en précision équilibrée, contre **55,714 % CUT**, 55,602 % pour l’âge seul, 55,599 % pour le successeur d’une lettre et 55,508 % pour la rotation. Brier : 0,245600 contre 0,245642 CUT, mais les marges seules sont meilleures (0,245567). L’écart par rapport à la rotation est +0,090 point, intervalle mensuel 95 % [−0,009 ; +0,192], sans gain établi. Sur 43 056 ajustements, la grammaire trouve un successeur dans 23 921 cas (55,6 %), contre 23 114 avec rotation ; 526 décisions changent vs rotation et 166 vs âge seul. Les masques de disponibilité de la rotation et du candidat ne sont pas strictement identiques.

Ridge avec plis mensuels, embargo 20 heures, corpus Bitstamp H1 antérieur à 2022 (empreintes dans les métriques), repli exact CUT sur 744 origines. Réserve fermée. Test de future modifié et deux replays identiques pour les agrégats et prédictions privées. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.suffixecho_h1 exotic600/a`.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/suffixecho_h1.py)
