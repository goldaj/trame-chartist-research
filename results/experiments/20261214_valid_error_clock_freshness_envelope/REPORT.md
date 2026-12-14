# VALID · La fraîcheur ne donne pas plus de portée à l’horloge d’erreur

Sur **8 760 heures** de 2021, l’écart d’horloge brut ne peut atteindre que **99 erreurs** de CUT sous correction plafonnée à 0,02 × signal. Même en réparant les 99 sans en créer, la précision équilibrée plafonnerait à **54,936 %**. Atténuer par l’âge de la dernière erreur ne laisse que **95** erreurs atteignables et ramène le plafond à **54,890 %**.

À J+1, 10 décisions potentiellement modifiables, 5 erreurs atteignables et **57,062 %** si toutes étaient corrigées. L’atténuation ne change aucune des dix. La dernière erreur ne date en moyenne que d’un pas environ, ce qui explique le peu de portée retirée par le facteur fixé. Ce sont des bornes idéales **sur 2021**, pas des scores de systèmes ni des limites pour d’autres grammaires.

Aucun nouvel ajustement. Les deux polarités sont considérées pour la borne et les inégalités suivent le seuil strict du repère. L’enveloppe atténuée est incluse dans l’enveloppe brute ; vérification UTC et cinq perturbations du futur par horizon. `OPENBLAS_NUM_THREADS=1 python run.py CUT.npz TWIN.npz` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).