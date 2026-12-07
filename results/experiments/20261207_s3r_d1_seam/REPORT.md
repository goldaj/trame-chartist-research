# D1-262 SEAM — information aux coutures horaires

[Protocole](../../../research/s3r_d1/PROTOCOL_262_SEAM.md) · [Code](../../../research/token_grammar/seam_d1.py) · [Mesures](metrics.json)

Séparer le déplacement entre deux bougies H1 de leur corps. 81,58 % des coutures ont un écart non nul, sans prétendre qu’il s’agit d’un trou de marché. Le témoin permute leur position, conservant leurs marges mais modifiant alignement et suffixe. Fixture à mêmes clôtures et ouvertures différentes ; deux exécutions identiques.

1 826 jours : coutures **53,266 %**, contre **54,521 % TWIN**, 54,326 % pour les corps, 54,097 % pour les coutures permutées. 71 décisions modifiées. Delta contre TWIN −1,254 point (IC95 −2,119 à −0,408), et −0,831 point contre la permutation (IC95 −1,736 à +0,072). Aucune raison de promouvoir cette grammaire. Ne pas inverser après coup ; aucune réserve ouverte.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.seam_d1 --out out/d1-262`.
