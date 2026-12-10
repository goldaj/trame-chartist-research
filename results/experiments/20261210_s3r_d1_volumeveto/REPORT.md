# D1-852 · VOLUMEVETO

Le premier désaccord entre nombre de bougies haussières/baissières et volume pondéré par le sens de leur corps ne ferme le mot que s’il résiste au retrait de la bougie la plus volumineuse. Sur **1 826 origines** de 2017–21, **289** fenêtres ferment le mot (15,83 %), contre **1 114** sans exigence de robustesse et **57** en H2. Les données de volume agrégées par bougie ne décrivent pas le sens des ordres.

TRAIN long : **54,334 %** de précision équilibrée contre **54,521 % TWIN**, écart de −0,186 point (IC apparié mensuel 95 % **[−0,695 ; +0,322] point**), 25 décisions modifiées. À frontière identique, supprimer les champs du retrait donne **54,512 %**. Le témoin sans robustesse donne **54,300 %** et H2 **54,393 %**. TRAIN court du candidat **54,097 %**. Brier du candidat long 0,247660 contre 0,247736 TWIN, écart descriptif uniquement. Aucun gain de direction établi.

Test synthétique : désaccord d’abord fragile, puis robuste ; modifier la suite ou l’unité des volumes ne change pas le token fermé. Deux relectures CPU identiques jusqu’aux sorties privées. Réserve fermée, comparatif or non réalisé, pas de test indépendant.

Reproduction avec le cache horaire épinglé : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/volumeveto_d1_852.py sortie`. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/volumeveto_d1_852.py) · [Agrégats](metrics.json).
