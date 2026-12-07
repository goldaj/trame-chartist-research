# D1-265 QUEUEWALK — activité par bloc et frais, à disponibilité prudente

[Protocole](../../../research/s3r_d1/PROTOCOL_265_QUEUEWALK.md) · [Code](../../../research/token_grammar/queuewalk_d1.py) · [Mesures](metrics.json)

Quatre rapports sur six changements du réseau agrégeant transactions par bloc et frais par transaction, décalés de deux jours après clôture, sans prétendre dater la publication. Le cas artificiel préserve les marges mais change l’alignement. Deux exécutions identiques, mêmes dates et fallback TWIN.

1 826 origines : **52,774 %**, **54,521 % TWIN**, 53,241 % via frais réordonnés et 54,266 % via fenêtre plus ancienne. 235 décisions modifiées. Delta contre TWIN −1,747 point (IC95 −3,120 à −0,369). Le léger mieux en Brier brut ne compense pas la baisse directionnelle. Ni promotion ni réglage ; aucune réserve ouverte.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.queuewalk_d1 --out out/d1-265`.
