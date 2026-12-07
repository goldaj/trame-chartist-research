# D1-261 SKYBRIDGE — ponts de visibilité de part et d’autre de la courbe

[Protocole](../../../research/s3r_d1/PROTOCOL_261_SKYBRIDGE.md) · [Code](../../../research/token_grammar/skybridge_d1.py) · [Mesures](metrics.json)

Le token lit la densité et la longueur moyenne des liaisons qui surplombent (ou passent sous) tous les points intermédiaires. Le cas artificiel distingue un creux d’une bosse à retour net égal. Témoin : deux blocs centraux intervertis, qui gardent les bords, le retour net et les marges. Cohorte de 1 826 jours, deux exécutions identiques.

Direction équilibrée **54,182 %** contre **54,521 % TWIN**, 54,037 % pour les marges, 54,360 % pour le témoin réordonné. Seulement dix décisions changées. Écart vs TWIN −0,339 point (IC95 −0,742 à +0,019) ; vs ordre modifié −0,178 (−0,602 à +0,212). Brier quasiment identique. Pas d’avantage établi, ni promotion, ni réserve ouverte.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.skybridge_d1 --out out/d1-261`.
