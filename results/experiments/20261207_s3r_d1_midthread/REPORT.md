# D1-281 MIDTHREAD — lisser l’observation, garder l’événement prédit

[Protocole](../../../research/s3r_d1/PROTOCOL_281_MIDTHREAD.md) · [Code](../../../research/token_grammar/midthread_d1.py) · [Mesures](metrics.json)

Huit paquets de trois H1 clôturées, chaque point est une médiane ; témoins première/dernière clôture à cadence identique. Un point final artificiellement isolé ne déplace pas la médiane. Cible D1 identique à TWIN, pas de lissage des labels. Deux exécutions identiques.

1 826 origines : **53,478 %** contre **54,521 % TWIN**, 53,800 % pour dernière clôture, 54,351 % pour première. 204 décisions changées. Delta contre TWIN −1,043 point (IC95 −2,585 à +0,719), contre dernier point −0,322 (−1,590 à +1,037). Lisser les entrées de cette manière n’apporte pas un gain établi. Aucun réglage ni réserve ouverte.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.midthread_d1 --out out/d1-281`.
