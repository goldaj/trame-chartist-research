# H1-338 SKYBRIDGE — ponts de visibilité et horizon horaire

[Protocole](../../../research/s3r_exotic/PROTOCOL_338_SKYBRIDGE.md) · [Code](../../../research/token_grammar/skybridge_h1.py) · [Mesures](metrics.json)

Transfert sans réglage de D1-261, 24 H1 closes. Les deux graphes comptent les ponts au-dessus et au-dessous des points intermédiaires. Témoins : marges seules et deux blocs de 6 h intervertis. Cas synthétiques et deux relectures identiques.

Sur 43 800 origines, **55,71465 %** contre **55,71427 % CUT**, soit +0,00038 point (IC95 −0,0175 à +0,0186), 20 décisions différentes. +0,00248 point face au témoin à blocs intervertis (IC95 −0,0137 à +0,0190). Ni amélioration attribuable à l'ordre ni amélioration du repère établie. Aucun réglage, réserve ou promotion.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.skybridge_h1 --out out/h1-338`.
