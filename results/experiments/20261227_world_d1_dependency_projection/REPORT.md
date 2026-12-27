# Dépendance jointe avec marges directionnelles verrouillées

Protocole préalable [ac443f2](https://github.com/goldaj/trame-chartist-research/commit/ac443f28189571e14ef18dc39e1210ed3a07bd34). 728 TRAIN / 731 TEST jours communs, mêmes 16 archives Bitstamp que lot joint précédent. 7 bras, deux exécutions identiques. IPF converge en au plus 38 cycles, erreur marginale maximale 9.987e-11, fixtures identité/produit/rapport croisé PASS. Scores calculés avant toute mise à jour par la vraie réponse. 

| Bras | Top1 joint % | NLL joint | NLL marges | Terme dépendance | Borne gain NLL vs ROOT | BTC BA % |
|---|---:|---:|---:|---:|---:|---:|
| ROOT | 29.412 | 1.99482 | 2.79257 | -0.79776 | 0.00000 | 50.000 |
| OWN | 26.813 | 2.77736 | 2.77736 | -0.00000 | -0.85570 | 57.362 |
| JOINT-WORLD | 36.389 | 2.07081 | 2.78723 | -0.71642 | -0.10215 | 57.515 |
| IPF-OWN | 38.851 | 2.01504 | 2.77736 | -0.76233 | -0.03753 | 57.362 |
| IPF-WORLD | 38.440 | 2.04534 | 2.80798 | -0.76265 | -0.06856 | 57.515 |
| ONLINE-ROOT | 31.737 | 1.98605 | 2.77847 | -0.79242 | 0.00214 | 49.749 |
| ONLINE-IPF-OWN | 38.851 | 2.01170 | 2.77736 | -0.76567 | -0.03592 | 57.362 |

IPF-OWN prédit **38,851 %** de tokens à quatre signes contre **26,813 %** pour OWN indépendant (+12,038 points), sans changer **aucune des 2 924 décisions directionnelles** (quatre actifs ×731 jours). NLL 2,015 contre 2,777, borne gain +0,673 nats. La projection réduit le terme de dépendance sans quasiment modifier les pertes des marges (erreur numérique <1e-10). Contre ROOT statique NLL1,995, IPF-OWN reste légèrement inférieur : −0,02022 nats de gain, borne −0,03753. TOP1 et NLL ne mesurent pas la même chose.

**Apprendre à chaque nouvelle réponse** améliore le témoin global : ONLINE-ROOT NLL 1,98605 contre 1,99482, gain +0,00876 nats, borne +0,00214 ; diminution sur 2020 et 2021 séparément. Mais BTC BA 49,749 %. ONLINE-IPF-OWN conserve exactement les quatre directions OWN et top1 38,851 % ; NLL2,01170, amélioration descriptive de 0,00334 nats contre IPF-OWN (non prévue comme contraste avec intervalle), reste derrière ROOT en NLL. Le feedback ne devient donc pas un gain directionnel ; il peut améliorer la densité jointe et modéliser la dépendance sans détériorer les décisions marginales. Moniteur réutilisé : pas de confirmation indépendante. TWIN non apparié, aucun 60 % atteint, aucune promotion. Aucun prix, poids ni décisions unitaires publiés. Reproduction `python runner.py <6 dossiers historiques>`.
