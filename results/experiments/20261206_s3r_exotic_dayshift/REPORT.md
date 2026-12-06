# H1-164 · DAYSHIFT

**Les fenêtres civiles locales n'améliorent pas la direction horaire.** Sur 43 800 origines, **55,648 %** contre **55,714 %** pour CUT (−0,066 point ; IC apparié mensuel 95 % [−0,130 ; +0,002]). Aucune année et 185 décisions modifiées. L'heure UTC fixe atteint 55,682 %, la fenêtre décalée de trois heures 55,674 %. Brier du candidat 0,245641 contre 0,245642 pour CUT.

Chaque fenêtre intervient 3 915 fois ; elle diffère de son témoin UTC sur 1 530 origines pour Londres et 1 700 pour New York. C'est un test de rythmes civils, pas d'heures officielles d'ouverture ou de causalité boursière. Horloges historiques épinglées par SHA-256, fixtures été/hiver et week-end, mutation future et replay bit à bit. Aucun gain promu, aucune réserve ni détail individuel publié.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_164_DAYSHIFT.md) · [Code](../../../research/s3r_exotic/dayshift.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.dayshift --out exotic164`. Reconstituer auparavant CUT H1-54.
