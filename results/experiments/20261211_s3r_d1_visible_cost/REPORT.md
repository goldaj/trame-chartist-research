# D1-1035 — Visibilité à coût de saut

Précontrôle UTC, énumération des 324 fixtures et deux relectures identiques. **57 clôtures** sur 1 826 origines, dont **47 fenêtres disjointes**. TRAIN principal exactement 40 motifs (34 disjoints), donc tout juste ajustable ; TRAIN court seulement 15, sans ajustement. Le contrôle coût égal sans filtre ferme 1 442 fois.

Précision équilibrée **53,597 %**, strictement identique après masquage des champs et avec la durée seule. Coût égal sans filtre : 53,326 %, histogramme : 53,487 %, TWIN : **54,521 %**, IC apparié [−2,186 ; +0,345] points contre TWIN. Brier 0,247652 contre 0,247736 TWIN, mais inférieur très légèrement après masquage (0,247652 arrondi). TRAIN avec 2012 : 53,453 %. Pas de gain de direction ni d’apport marginal établi. Le coût crée une règle distincte du chemin horizontal à coût unitaire, qui n’a jamais été testé sur marché faute de support.

Rejeu : `PYTHONPATH=. python research/token_grammar/visible_cost_d1_1035.py /tmp/trame-d1-1035`. Aucun prix exporté, réserve fermée.
