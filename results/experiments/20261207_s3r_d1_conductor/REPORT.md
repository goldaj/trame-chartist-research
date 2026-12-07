# D1-117 · CONDUCTOR

**53,86 %** en transférant les erreurs horaires déjà connues, contre **54,52 %** pour TWIN, écart −0,66 point (IC apparié mensuel 95 % [−1,71 ; +0,34]). Dix mois gagnants sur 56 ajustables. Les seules prévisions H1 sans les erreurs donnent 54,58 % (une décision changée face à TWIN), et les erreurs décalées donnent 53,37 %. Brier du candidat 0,247800 contre 0,247736 pour TWIN.

1 820 origines appariées, 1 703 ajustables ; 57 décisions changent sur 1 826 (3,10 % de masse équilibrée), trop peu pour combler 15,48 points sur cette cohorte, même toutes corrigées. Les erreurs horaires lues sont déjà résolues depuis au moins une heure, pas des labels de la cible quotidienne. Les observations horaires et quotidiennes ne constituent pas deux validations indépendantes. Fixtures même prévision/différente surprise, trou et mutation après l'origine ; TWIN et replay bit à bit. Aucun gain promu, aucune réserve ouverte ni donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_117_CONDUCTOR.md) · [Code](../../../research/s3r_d1/conductor.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.conductor --out daily117`. Reconstituer auparavant TWIN D1-38 et CUT H1-54.
