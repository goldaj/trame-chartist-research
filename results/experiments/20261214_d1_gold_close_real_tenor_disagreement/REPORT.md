# D1 · PAXG ajoute une seule correction à la porte taux réels

Sur les **184 jours** du second semestre 2021, PAXG fait **55,003 %** contre **54,477 %** pour TWIN, mais cet écart de +0,526 point vient d’**une seule correction**, sans erreur ajoutée, et la borne exploratoire basse vaut exactement zéro. PAXG décalé donne **54,441 %** (1 correction, 1 dommage) et les deux signes des taux **53,915 %** (0/1). Les deux signes de taux sont opposés par construction et leurs résultats ne sont pas indépendants.

La porte s’ouvre sur **16 dates** TRAIN et **18 dates** MONITOR, sans chevauchement de ces épisodes à la frontière semestrielle à J+1. Pas de résultats par cas. Sous la marge prévue et le précontrôle UTC (trois cas), PAXG est un proxy coté en USDT ; aucun comblement du passé ni horloge de première réception du taux revendiquée. Le résultat mérite d’être conservé, pas optimisé ni promu sur un seul exemple ; cette cohorte n’est pas la réserve.

`OPENBLAS_NUM_THREADS=1 python run.py REAL_2021.xml DOSSIER_PAXG TWIN.npz` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).