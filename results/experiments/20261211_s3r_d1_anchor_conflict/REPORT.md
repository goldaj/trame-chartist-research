# D1-1038 — Conflit des ancres optimales

Précontrôle UTC, fixture corrigée et deux relectures identiques. **516 clôtures** sur 1 826 origines, **115 fenêtres de dix jours disjointes** ; TRAIN 378/81. Le témoin à égalité de coûts sans imposer de conflit ferme 1 757 fois.

Précision équilibrée **51,690 %** contre **54,521 % TWIN**, perte de 2,831 points (IC apparié [−4,438 ; −1,285]). Durée 51,698 %, détails masqués 51,639 %. Même conclusion avec TRAIN plus court (52,639 %) ou remontant à 2012 (51,766 %). Brier 0,247804 contre 0,247736 TWIN. La simple égalité de coûts donne **54,546 % nominal**, soit +0,025 point, sans preuve de gain. Le filtre de conflit semble surtout retirer de bonnes origines ou dégrader l’ajustement ; l’attribution devra être testée contre une porte appariée, pas déduite des scores. Même canon que H1-1138.

Rejeu : `PYTHONPATH=. python research/token_grammar/anchor_conflict_d1_1038.py /tmp/trame-d1-1038`. Sorties individuelles privées ; réserve fermée.
