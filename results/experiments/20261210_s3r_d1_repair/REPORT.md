# D1-953 — PAIRE DE CORRECTION UNIQUE

**54,258 %** contre **54,521 % TWIN**, et **54,139 %** pour une paire quelconque au masque apparié. Écart contre la référence −0,263 point, intervalle mensuel 95 % [−1,365 ; +0,970] point. On observe 438 fermetures uniques, contre 796 premières solutions quelconques et 656 d’ambiguïté. Le léger écart face au témoin ne valide pas la cible. Même famille, 1 826 dates, deux passes exactes et UTC/DST, réserve fermée.

[Protocole avant fit](https://github.com/goldaj/trame-chartist-research/commit/90303c2460b4cdb8be68c90fd6d284c350840f3a). Commande : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/repair_d1_953.py /tmp/trame-d953`.
