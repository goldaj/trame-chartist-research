# H1-969 · Les centres prix-volume ne valident pas de gain horaire
Sur **43 800 origines**, dont **22 974** fermetures actives, CHRONO-PIVOT obtient **55,668 % contre 55,714 % CUT**. Écart −0,046 point (IC mensuel [−0,119 ; +0,024]), 296 décisions modifiées. Les témoins font 55,697 % sans frontière, 55,686 % avec volumes tournés et 55,654 % avec rangs de volume. Le test ne valide ni la coupe, ni l'idée que connaître l'ampleur du volume améliore ce découpage horaire.

Même famille que D1-880. Deux replays identiques et réserve fermée. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/chronopivot_h1_969.py /tmp/chronopivot969`.
