# H1-336 FIRSTPEAK — lire l’ordre invisible dans une bougie agrégée

[Protocole](../../../research/s3r_exotic/PROTOCOL_336_FIRSTPEAK.md) · [Code](../../../research/token_grammar/firstpeak_h1.py) · [Mesures](metrics.json)

Une fixture conserve OHLCV et suffixe tout en changeant l’ordre du plus haut et du plus bas. Sur 43 800 origines, ordre résolu dans 33 603 (76,7 %) et différent du témoin permuté dans 9 142 (20,9 %). Première et cinq dernières barres de la fenêtre M1 fixées, jamais de rendements recalculés à partir de la permutation. Deux lectures identiques.

| Bras | Direction originale | Départ médian sur 5 M1 |
|---|---:|---:|
| CUT | 55,714 % | 52,719 % |
| Rang de clôture seul | 55,627 % | 52,572 % |
| Rang et ordre vrai | 55,565 % | 52,648 % |
| Rang et ordre permuté | 55,559 % | 52,527 % |

Le départ médian change 2 273 étiquettes, sans réentraîner. L’ordre ne bat ni CUT ni le témoin permuté de façon démontrée : vs témoin +0,006 point (IC95 −0,173 à +0,177), après lissage +0,120 (−0,026 à +0,266). Le Brier original baisse légèrement mais sans avantage directionnel. Pas de promotion ni réserve ouverte. Éviter de chercher une permutation ou un délai gagnant a posteriori.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.firstpeak_h1 --out out/h1-336`.
