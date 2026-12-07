# H1-375 EVENTRESERVOIR — un modèle à mémoire non bayésien

[Protocole](../../../research/s3r_exotic/PROTOCOL_375_EVENTRESERVOIR.md) · [Code](../../../research/token_grammar/eventreservoir_h1.py) · [Mesures](metrics.json)

| Découpage | Non-linéaire sans récurrence | Réservoir récurrent |
|---|---:|---:|
| Fixe 6 h | 52,922 % | 53,417 % |
| Adaptatif | 52,631 % | 52,800 % |

Sur 43 800 origines, CUT reste à **55,714 %**. Le candidat adaptatif récurrent change **13 878 décisions** et reste sous le réservoir fixe de −0,617 point (IC95 de −1,189 à −0,052). Contre le témoin adaptatif sans mémoire, +0,169 point (IC95 de −0,132 à +0,468), donc pas de gain établi. Le meilleur score brut de ce 2×2 est le réservoir fixe, pas un candidat retenu. Les bras comparés ne diffèrent pas en nombre d'états ni en budget de sortie ; CUT est un repère externe plus riche.

Le modèle est inspiré des [réseaux à état d'écho](https://www.ai.rug.nl/minds/uploads/EchoStatesTechRep.pdf), mais l'état est réinitialisé à chaque origine pour lire seulement trois symboles : ce pilote ne teste pas une mémoire longue ni un réseau de bout en bout. Deux relectures identiques, trois graines agrégées sans sélection. Réserve fermée. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.eventreservoir_h1 --out out/h1-375`.
