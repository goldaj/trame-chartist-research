# D1-694 · TICRELEASE

Le pilote [H1-778](../20261209_s3r_exotic_ticrelease/REPORT.md) ne se reproduit pas à J+1. Sur 30 jours d'annonce, la composition corrige **deux directions et en dégrade trois**, les mêmes scores exacts que le net relatif ; gain brut sur 1 826 jours **−0,076 point** contre TWIN. La variante prudente corrige une seule direction et ne bat pas le témoin sans identité.

| Variante | Première origine D1 (30 annonces) | Variante prudente (30 annonces) | Global nominal (1 826 jours) |
|---|---:|---:|---:|
| TWIN | 46,61 % | 37,50 % | 54,521 % |
| Net relatif | 40,95 % | 37,50 % | 54,444 % |
| Net avec compensation, sans identité | 44,80 % | 41,07 % | 54,504 % |
| Net/100 Md$ borné | 40,95 % | 37,50 % | 54,444 % |
| Composition complète | 40,95 % | 41,07 % | 54,444 % |

Écart sur annonces nominales −5,66 points, IC trimestriel [−15,63 ; +5,88] ; au délai prudent +3,57, IC [0 ; +11,11]. Global nominal [−0,306 ; +0,147] point. Dans les deux cas, le Brier du typage est plus mauvais que TWIN et le témoin net seul. La hausse de l'exactitude globale brute du bras prudent à 54,580 % représente **une seule décision**. Pas de modèle promu.

[Corpus](../20261209_s3r_exotic_ticrelease/corpus.json) de 52 premières éditions inchangé, 22 apprises avant 2017, 30 exploratoires. Les 22 signes reconstitués avec les clôtures H1 concordent avec les clôtures journalières d'époque pour chacune des deux horloges. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/ticrelease_d1.py) · [Métriques et empreintes](metrics.json). Deux relectures CPU identiques (1,24 puis 1,11 s) : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.ticrelease_d1 daily694/a`, puis `b`. Prédictions individuelles privées, réserve fermée.
