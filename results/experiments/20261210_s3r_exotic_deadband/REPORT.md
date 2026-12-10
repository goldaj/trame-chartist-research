# H1-1030 — quasi-égalités d'amplitude

Sur 43 800 origines, la bande neutre d'un point de base fait **55,741 %** contre **55,714 % CUT** et **55,752 %** pour la condition sans bande. Le témoin arrondi fait **55,761 %**, et la durée seule **55,741 %**. IC mensuel de la bande contre CUT : **[−0,075 ; +0,129] point**. À masque commun (17 679 fermetures), l'écart de la bande à la version originale vaut −0,0023 point sur le TRAIN long et +0,0023 point sur le court. La correction est exploratoire et ne dépasse pas le témoin de façon robuste.

18 361 clôtures avec bande contre 20 215 exactes ; 682 nouvelles, 2 536 perdues. Ce sont deux variantes du même mécanisme. [Protocole avant fit](https://github.com/goldaj/trame-chartist-research/commit/6cbeabf72099d808eafad9b550bdf3c3f9affabe) ; deux calculs identiques. Reproduction : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/deadband_h1_1030.py /tmp/trame-h1030`. Aucun prix ou cas publié, aucune réserve.
