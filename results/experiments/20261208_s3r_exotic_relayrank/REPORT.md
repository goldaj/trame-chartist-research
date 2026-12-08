# H1-566 RELAYRANK

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/relayrank_h1.py). Mêmes champs et même support que [VENUERELAY](../20261208_s3r_exotic_venuerelay/REPORT.md). Les rangs sont calculés dans la seule fenêtre TRAIN de chaque pli. La fixture confirme ex æquo, valeur hors support, invariance à une transformation strictement croissante et indépendance envers les valeurs TEST. Les comparaisons portent sur le modèle linéaire et son recodage, pas sur un signal inédit.

Sur 43 800 origines, dont 36 611 ajustables, **55,656 %** en rangs alignés contre **55,722 %** en champs bruts (560 décisions différentes), **55,677 %** rangs tournés contre **55,698 %** bruts tournés. CUT **55,714 %** ; delta du candidat −0,058 point, IC95 % par mois [−0,215 ; +0,097]. Delta contre les champs bruts alignés −0,066 point, IC [−0,189 ; +0,069]. Sur support seul, **56,073 %** contre **56,143 %** CUT. Brier global du candidat 0,245634 contre 0,245611 champs bruts alignés. Aucun gain établi.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.relayrank_h1 exotic566/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
