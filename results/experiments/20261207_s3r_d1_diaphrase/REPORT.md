# D1-294 DIAPHRASE — deux découpages et un mélange par risque de rupture

[Protocole](../../../research/s3r_d1/PROTOCOL_294_DIAPHRASE.md) · [Code](../../../research/token_grammar/diaphrase_d1.py) · [Mesures](metrics.json)

| Frontières | Ridge | Mélange par risque de rupture |
|---|---:|---:|
| Fixes | 49,234 % | 49,369 % |
| Adaptatives : prix et activité | 50,927 % | 51,055 % |

Sur 1 826 origines (dont 1706 ajustables), TWIN **54,521 %**, modèle adaptatif direct sans risque auxiliaire **50,640 %**. Le modèle adaptatif avec auxiliaire change 755 décisions ; écart face à TWIN −3,466 points (IC95 de −6,948 à +0,015), et face à Ridge adaptatif +0,128 point (IC95 −2,203 à +2,591). Interaction découpage×modèle −0,007 point, non établie. La découpe réagit nominalement mieux que le témoin fixe mais le nouvel algorithme n'a pas d'avantage démontré comparé au Ridge sur cette représentation. Ce n'est pas un rejet des doubles horloges ou du non-linéaire.

Les futures frontières à quatre heures sont lues uniquement par les plis TRAIN, comme événement auxiliaire. En évaluation le mélange ne voit que la probabilité issue de TRAIN. Deux réexécutions identiques, pas de réserve ni ordre. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.diaphrase_d1 --out out/d1-294`.
