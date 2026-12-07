# H1-374 TWOPULSE — changer le découpage et le modèle

[Protocole](../../../research/s3r_exotic/PROTOCOL_374_TWOPULSE.md) · [Code](../../../research/token_grammar/twopulse_h1.py) · [Mesures](metrics.json) · [Laboratoire](../../../research/token_grammar/SEGMENTATION_LAB_20261207.md)

| Frontières | Ridge | Suffixes bayésiens |
|---|---:|---:|
| Fixes, 6 heures | 53,199 % | 53,230 % |
| Adaptatives, course des amplitudes | 52,914 % | 52,618 % |

CUT **55,714 %** ; témoin bayésien à durée fixe appariée **53,444 %** (7h dans 53 mois, 6h dans 6 mois). Sur 43 800 origines, 43 056 sont ajustables ; le candidat modifie 15 029 décisions, loin d'une simple correction marginale. La différence d'effet des frontières (Bayes contre Ridge) vaut −0,328 point (IC95 de −0,803 à +0,137), pas d'interaction établie. Notre découpage adaptatif ne gagne avec aucun des deux décodeurs. Les bras du 2×2 n'ont reçu que la grammaire H1 ; la comparaison à CUT plus riche n'isole pas le facteur de segmentation. Le test ne rejette ni les grammaires événementielles, ni les modèles probabilistes en général.

Deux relectures identiques, cas artificiels qui distinguent les frontières à marges égales et isolent les suffixes, épreuve sans futur et après lacune. Réserve fermée. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.twopulse_h1 --out out/h1-374`.
