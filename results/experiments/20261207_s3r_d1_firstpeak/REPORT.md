# D1-260 FIRSTPEAK — ordre des extrêmes dans la journée précédente

[Protocole](../../../research/s3r_d1/PROTOCOL_260_FIRSTPEAK.md) · [Code](../../../research/token_grammar/firstpeak_d1.py) · [Mesures](metrics.json)

Le token relit 22 H1 closes. Ordre résolu sur 1 729/1 826 jours ; permutation change l’ordre sur 278, mais garde la première et les cinq dernières barres. Mêmes masques et prédictions de référence. Fixture OHLCV égale, ordre inversé, et deux relectures identiques.

| Bras | Direction originale | Départ médian sur 5 H1 |
|---|---:|---:|
| TWIN | 54,521 % | 51,487 % |
| Rang de clôture seul | 54,444 % | 51,410 % |
| Rang et ordre vrai | 53,580 % | 50,546 % |
| Rang et ordre permuté | 53,860 % | 50,715 % |

Le lissage change 127 étiquettes, sans réentraînement et sans avantage du mot chronologique. Delta vs TWIN −0,941 point (IC95 −2,134 à +0,255). Contre le rang seul, −0,864 point (IC95 exploratoire −1,577 à −0,149). Aucun résultat promu ; les réserves restent fermées. Clore ce mécanisme sans chercher un meilleur ordre ou délai dans la même cohorte.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.firstpeak_d1 --out out/d1-260`.
