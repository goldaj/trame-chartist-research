# D1-118 · WINDING

**54,19 %** en lisant les tours de la courbe prix-volume autour de son centre, contre **54,52 %** pour TWIN, écart −0,33 point (IC apparié mensuel 95 % [−0,62 ; −0,06]). Aucune année gagnante face à TWIN. Le déterminant sans angle ne modifie aucune décision et la rotation du volume donne 54,13 %. Brier du candidat 0,247755 contre 0,247736 pour TWIN.

8 décisions changent sur 1 826 (0,43 % de masse équilibrée), trop peu pour combler 15,48 points sur cette cohorte, même toutes corrigées. Le contrôle par aire n'a pas forcément la même dispersion numérique que l'angle, même à géométrie normalisée ; ce n'est pas nécessaire pour constater l'absence de gain face à TWIN. Le carré artificiel révèle une orientation inversée au retournement. Séries plates, traversée du centre, unités et futur testés. TWIN et replay bit à bit, aucune réserve ou donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_118_WINDING.md) · [Code](../../../research/s3r_d1/winding.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.winding --out daily118`. Reconstituer auparavant TWIN D1-38.
