# H1-366 PRISM-PATH — orientation des triples corps, mèche, volume

[Protocole](../../../research/s3r_exotic/PROTOCOL_366_PRISM.md) · [Code](../../../research/token_grammar/prism_h1.py) · [Mesures](metrics.json)

PRISM-PATH distingue cet essai de l'ancien H1-277 PRISM (produits de Legendre). Aucun changement du protocole.

Sur 43 800 origines, **55,714 % dans les quatre bras**, aucune décision différente de CUT, bornes appariées nulles. Le Brier varie de moins de 0,0000001. Résultat nul pour le token et le décodeur gelés : le volume représenté en fraction de fenêtre et le plancher d'échelle du Ridge peuvent rendre le déterminant trop petit. Ce test ne permet pas de trancher la valeur du motif indépendamment de cette normalisation. Pas de changement d'échelle après mesure ni de réserve ouverte.

Fixtures d’orientation et de coupure ; deux relectures identiques pour mesures et prédictions privées. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.prism_h1 --out out/h1-366`.
