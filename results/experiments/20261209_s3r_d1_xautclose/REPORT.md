# D1-761 · XAUTCLOSE

**Exprimer BTC en or ne donne pas de gain établi.** Sept mois échantillonnés du [miroir XAU/USD bid déjà vérifié](../20261209_s3r_exotic_xausyncext/REPORT.md). Les deux jambes du ratio emploient exactement 17 h UTC, avec contrôle de trois clôtures consécutives du bid, sans report d’une cote du vendredi au week-end ni raccord PAXG. Dernière information sept heures avant l’origine ; cette règle ne prouve pas une première réception. Cible : BTC/USD à minuit le lendemain, inchangée.

Seuil de pilote à peine atteint : TRAIN court **24 jours** (2015–16), long **48** (2013–16), MONITOR **37 jours** parmi les 1 826 d’origine, dans 14 semaines (17 hausses, 20 autres). Elles appartiennent surtout aux mois source novembre 2018, juillet 2019 et septembre 2020. Le tableau est **strictement apparié sur ces 37 jours**.

| Variante | BA TRAIN court | BA TRAIN long |
|---|---:|---:|
| TWIN apparié | 51,324 % | 51,324 % |
| BTC seul, résidu | 33,824 % | 50,147 % |
| BTC/or, clôtures synchrones | 36,765 % | 48,824 % |
| BTC moins or déjà décalé de 24h | 49,265 % | 57,647 % |
| BTC et or en champs séparés | 58,971 % | 64,412 % |
| Calendrier seul en plus de TWIN | 56,029 % | 56,029 % |

Le ratio long cède **2,50 points** sur le support (IC descriptif hebdomadaire [−7,69 ; 0,00]) et ne change qu’une décision ; **54,461 %** sur toutes les dates contre **54,521 %** TWIN. La variante secondaire **BTC et or séparés** donne un meilleur chiffre brut (14 décisions changées et **54,699 %** sur la cohorte pleine, +0,178 point) ; les **64,41 %** ne concernent que les 37 jours. Son intervalle hebdomadaire brut de différence sur ces jours [+0,19 ; +25,00] est descriptif, non corrigé pour la comparaison de variantes, très large et non confirmatoire. Il faut d'abord élargir une période avant 2022 avec la règle gelée, sans sélectionner dates ni seuils sur ce petit lot. Pas de nouvelle grammaire ni conclusion générale.

[Protocole avant analyse](PROTOCOL.md), [code](../../../research/token_grammar/xautclose_d1_761.py), [Brier, agrégats et empreintes](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/xautclose_d1_761.py <sortie>`. Réserve 2022–26 fermée, aucun ordre, aucun prix ou résultat individuel republié.
