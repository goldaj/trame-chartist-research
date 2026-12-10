# H1-1052 — ABLATION DU MODULE RAPIDE

À frontières identiques, le signe seul et la valeur initiale font **55,713 %** tous deux. Retirer entièrement ce champ fait 55,718 %, et choisir le signe terminal sans coupe **55,725 %**, contre **55,714 % CUT**. Marges descriptives minimes ; l’intervalle principal contre CUT est [−0,084 ; +0,085] point. Ni la valeur du module rapide ni la coupe ne démontrent de gain sur les 43 800 origines. Même famille, deux sorties, réserve fermée.

[Protocole avant fit](https://github.com/goldaj/trame-chartist-research/commit/4e000bee93c96be6919df4ec76d792c55391e198). Commande : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/leakabl_h1_1052.py /tmp/trame-h1052`.
