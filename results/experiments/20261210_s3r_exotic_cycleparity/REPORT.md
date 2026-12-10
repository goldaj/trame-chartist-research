# H1-1037 — cycle des arêtes impaires

Sur les 43 800 origines, la coupe par parité ferme 40 524 fois ; le cycle sans annulation 42 074, et le retour simple 43 518. Le modèle long à parité obtient **55,680 %**, contre **55,714 % CUT**, **55,685 %** pour le cycle sans annulation au même masque, **55,669 %** pour la durée et **55,722 %** pour le retour simple. Contre CUT, −0,035 point ; IC apparié mensuel 95 % [−0,082 ; +0,013] point ; 97 décisions différentes. La version d’apprentissage court obtient 55,729 %, mais fait moins que sa durée (55,733 %) et son témoin apparié (55,738 %). Nouvelle frontière distincte, sans gain robuste de direction.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/6384844cdb53536eb74afa632fb2385005ffa24b), [preuve constructive](../20261210_gram_cycle_parity/REPORT.md), deux passes identiques. Réserve fermée. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/cycleparity_h1_1037.py /tmp/trame-h1037`.
