# D1-562 DURATIONFEEDBACK — la durée change les mots, pas le score face au témoin

Une fois un mot fermé, sa durée choisit le seuil du mot suivant. La règle ferme **4 745 mots** sur les 1 706 fenêtres ajustables, contre **4 490** pour l’alternance prédéfinie. Le dernier mot reste ouvert dans 1 275 fenêtres (74,7 %) ; son âge est mesuré sans extrapoler sa fin. Le nouveau parse produit 1 119 signatures différentes et modifie 117 décisions face à l’alternance, pas une simple copie par réétiquetage.

Sur les 1 826 jours : **51,978 %** de précision équilibrée contre **51,953 %** alternance, **51,808 %** seuil fixe, **52,766 %** marges seules, et **54,521 %** TWIN. Écart face à l’alternance +0,025 point (IC95 mensuel [−1,143 ; +1,165]), face à TWIN −2,543 points (IC95 [−3,984 ; −0,946]). Brier 0,248021 contre 0,247736 TWIN. Cette règle précise ne valide pas l’hypothèse des seuils dynamiques ; on ne généralise pas aux autres déclencheurs.

[Protocole préalable](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/durationfeedback_d1.py). Deux replays exacts (métriques et prédictions privées) par `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.durationfeedback_d1 daily562/a`. Fixture de seuil, stabilité des fermetures acquises et modification post-origine vérifiées. Réserve fermée.
