# D1-284 ISLANDFLOOD — les îlots d'amplitude

[Protocole](../../../research/s3r_d1/PROTOCOL_284_ISLANDFLOOD.md) · [Code](../../../research/token_grammar/islandflood_d1.py) · [Mesures](metrics.json)

Sur 1 826 origines dont 1 706 ajustables, les longueurs normalisées de plages fortes consécutives donnent **54,580 %**, contre **54,521 %** pour TWIN, **54,529 %** pour l'ordre permuté et **54,232 %** pour les effectifs seuls. La longueur ne modifie qu'une décision face à TWIN. Écart de +0,059 point (IC95 de 0 à +0,181), borne corrigée nulle contre TWIN et la permutation, Brier pratiquement identique. Ce n'est pas une amélioration établie ; garder TWIN. Pas de nouveau seuil, source ou jeu réservé.

Les fixtures distinguent îlots et dispersion à marges égales. Rejouer avec `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.islandflood_d1 --out out/d1-284` : deux passages donnent le même JSON et la même archive privée, octet pour octet.
