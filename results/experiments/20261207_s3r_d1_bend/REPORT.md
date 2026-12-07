# D1-122 · BEND

**52,77 %** en ajoutant des champs séparés pour les queues hautes et basses, contre **54,52 %** pour TWIN, écart −1,75 point (IC apparié mensuel 95 % [−4,47 ; +1,06]). Deux années devant TWIN, et deux devant chacun des autres témoins. Les copies linéaires donnent 53,46 %, et les puissances 52,31 %. Brier du candidat 0,248798 contre 0,247736 pour TWIN.

Les 26 champs ajoutés changent 586 décisions (32,02 % de masse équilibrée), plus du double de la marge à récupérer en théorie sur cette cohorte, mais avec un effet mesuré négatif. Sur 40 champs totaux, rang centré de 30–31 pour BEND, 38 pour les puissances et 14 pour les copies bornées (qui n'ajoutent pas de source). Le test distingue les deux queues et les constantes, et vérifie que le futur et les autres lignes de score n'interviennent pas dans l'apprentissage des niveaux. TWIN et replay bit à bit, aucune réserve ni sortie individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_122_BEND.md) · [Code](../../../research/s3r_d1/bend.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.bend --out daily122`. Reconstituer auparavant TWIN D1-38.
