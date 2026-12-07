# D1-287 MISALIGN — positions à 6 h / 24 h / 7 j

[Protocole](../../../research/s3r_d1/PROTOCOL_287_MISALIGN.md) · [Code](../../../research/token_grammar/misalign_d1.py) · [Mesures](metrics.json)

Sur 1 826 origines : 6h **53,613 %**, 24h **53,986 %**, 7j **54,173 %** ; empilement **53,207 %**, désaccord **53,232 %**, témoin retardé **53,503 %**, TWIN **54,521 %**. 187 changements face à TWIN, écart −1,289 point (IC95 de −2,869 à +0,400). Comme à H1, la fusion de ces positions reste nominalement sous chacune des échelles seules. Les deux champs de désaccord ne dépassent ni TWIN ni le témoin retardé ; ne pas ajuster les fenêtres après mesure.

Deux relectures identiques, contrôles d'invariance, de manque et de futur. Réserve fermée. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.misalign_d1 --out out/d1-287`.
