# H1-973 · SPLICE-JOINT : combiner les deux garanties ne bat pas CUT

Sur **43 800 origines** H+1, 29 142 fenêtres connaissent une transition vers un signe résistant simultanément à une heure retirée et à une paire adjacente retirée. Le modèle primaire donne **55,620 %** contre **55,714 %** CUT, écart −0,094 point (IC mensuel [−0,168 ; −0,027]). Sur le même TRAIN 2013–16 (35 044 heures), les témoins donnent 55,605 % (OR), 55,610 % (paire seule), 55,626 % (heure seule), 55,635 % (pas de coupe). Le TRAIN plus récent 2015–16 (17 524 heures) donne 55,671 % à la combinaison AND ; aucun des bras ne dépasse CUT.

La règle porte sur les entrées dans un état certifié, pas sur la présence finale du certificat. OR peut donc donner moins de transitions effectives qu’un certificat seul si les certificats se relaient sans repasser par un état vulnérable. Deux replays identiques et préfixe invariant à l’ajout futur, aucune lecture de réserve, aucune nouvelle grammaire canonique comptabilisée.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/splicejoint_h1_973.py /tmp/splicejoint973`.
