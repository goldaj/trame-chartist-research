# H1-1080 · FUITE DIAGONALE
**14 252/43 800 origines (32,54 %)** ferment au premier trou de la grille binaire qui ne rejoint le bord que par une diagonale. Le témoin orthogonal ferme 16 319 fois, l’étanche 3 549 fois, le volume permuté par paires 14 223. Les nombres ne sont pas additifs : une fenêtre peut contenir plusieurs types de poche. Test synthétique à histogrammes égaux et stabilité de la première coupe ; double rejeu à un CPU. 
 
TRAIN 2013–16 : 55,673 % complet, 55,673 % orthogonal au millième, 55,661 % étanche, 55,669 % durée seule, 55,654 % à frontière fixe après permutation, **55,714 % CUT**. Face à CUT : −0,041 point, IC mensuel 95 % [−0,133 ; +0,051]. Face au masque permuté : +0,019 point [−0,020 ; +0,057]. Le complet donne 55,661 % avec l’entraînement plus court et 55,459 % avec 2012. Le test de connectivité fait varier les frontières mais ne valide pas de gain de direction. Cas privés, pas de test sur la réserve.
 
`PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/diagleak_h1_1080.py experiments-local/diagleak_h1_1080/a`.
