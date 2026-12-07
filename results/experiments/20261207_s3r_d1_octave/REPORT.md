# D1-113 · OCTAVE-D1

**54,29 %** de précision équilibrée avec les rapports par octaves, contre **54,52 %** pour TWIN, écart −0,23 point (IC apparié mensuel 95 % [−0,90 ; +0,45]). Deux années devant TWIN. La proximité d'amplitude à témoin non périodique obtient 54,39 % et le réappariement 54,25 %. Brier du candidat 0,247752, contre 0,247736 pour TWIN.

42 décisions changent sur 1 826 (2,36 % de masse équilibrée), trop peu pour combler 15,48 points sur cette cohorte, même toutes corrigées. Le code reprend l'encodeur horaire H1-187 sur la journée déjà close : les deux lectures ne constituent pas deux validations indépendantes. Fixtures rapports 2 et 4, signe, silence, invariance d'échelle et avenir. TWIN et replay bit à bit. Aucun gain promu, aucune période réservée ouverte, aucune donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_113_OCTAVE.md) · [Code](../../../research/s3r_d1/octave.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.octave --out daily113`. Reconstituer auparavant TWIN D1-38.
