# H1-363 MIDTHREAD — lisser l’observation des minutes sans changer la cible

[Protocole](../../../research/s3r_exotic/PROTOCOL_363_MIDTHREAD.md) · [Code](../../../research/token_grammar/midthread_h1.py) · [Mesures](metrics.json)

Huit paquets de trois M1, dernière M1 close à t−2 min, médiane puis quatre ratios TRISCOPE. Témoins première/dernière clôture à cadence identique. Deux relectures identiques. 43 800 origines : **55,625 %** contre **55,714 % CUT**, 55,637 % au dernier point, 55,628 % au premier. 853 décisions changent. Delta contre CUT −0,089 point (IC95 −0,212 à +0,052), contre dernier point −0,011 (−0,138 à +0,104). Pas d’avantage établi du lissage de l’entrée. Cible originale inchangée, pas de promotion ni réserve ouverte. Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.midthread_h1 --out out/h1-363`.
