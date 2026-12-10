# H1-1038 — quorum hérité du mot précédent

**55,689 %** de précision équilibrée contre **55,714 % CUT** sur 43 800 origines. La grammaire dispose de 43 782 fenêtres complètes et ferme sur 13 461 ; l’inversion du choix ferme sur 16 192 et l’orientation fixe sur 13 013 ou 16 640 selon l’ordre. Le mécanisme change donc la coupe mais ne bat ni les deux orientations fixes (55,689 % et 55,696 %) ni le témoin souple sur le même masque (55,691 %). La version courte atteint 55,713 %, soit moins que le témoin apparié court (55,715 %), sans dépasser CUT. Le témoin souple long sur tout son support atteint 55,729 %, sans confirmation. Le candidat long change 63 décisions par rapport à CUT ; IC mensuel de la différence [−0,066 ; +0,014] point.

Il s’agit d’un mot de référence traité à quorum fixe puis d’un mot dont le découpage en dépend, pas d’une chaîne récursive de toutes les découpes. Les 18 origines de contexte incomplet conservent la référence.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/32c2680cbe38fe0f276cec2cee3b418006089587), [preuve constructive](../20261210_gram_borrowed_boundary/REPORT.md), deux passes identiques. Réserve fermée. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/borrowed_h1_1038.py /tmp/trame-h1038`.
