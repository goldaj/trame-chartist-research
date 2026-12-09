# H1-844 · XAUSYNCEXT

**Le ratio BTC/or synchronisé ne bat pas CUT sur sept mois échantillonnés.** Quatre nouveaux mois du [miroir minute bid épinglé](https://github.com/kevingtlin/Market-Data-Lab/tree/b60bd71d0e34a42cb962daf688ff252e73f409ca/xauusd/bid/m1) ont été validés (8,32 Mio de nouveaux CSV), avec trois mois déjà examinés dans [H1-830](../20261209_s3r_exotic_xaubrokerclock/REPORT.md). Les sept mois comptent 5 136 fenêtres horaires exactes. Aucune heure échantillonnée le samedi ne montre de variation dans le miroir. Une bougie est « fraîche » ici si au moins une des cinq dernières minutes affiche du mouvement ; ce n’est ni une première réception certifiée ni une transaction. Pas de report de cours pendant les trous, ni de raccord PAXG avant son existence.

Les deux jambes du ratio emploient leurs mêmes dates de clôture ; trois clôtures d’or sur trois sont contrôlées et la dernière donnée est **deux heures avant l’origine**. Les trois blocs de validation de source sont novembre 2018, juillet 2019 et septembre 2020, **1 384 heures communes sur 15 semaines**. TRAIN court **901 heures** (2015–16), long **1 799** (2013–16) ; ce sont sept mois disjoints, pas une série continue. Les quatre cibles qui franchissent la limite d’un mois de source restent sur l’heure cible prévue ; la BA par mois cible est non définie pour leur mini-lot à une seule classe.

| Variante, mêmes origines | BA TRAIN court | BA TRAIN long |
|---|---:|---:|
| CUT apparié | 56,098 % | 56,098 % |
| BTC seul, résidu | 56,383 % | 55,738 % |
| BTC/or, clôtures synchrones | 56,469 % | 55,964 % |
| BTC moins or déjà décalé d'une heure | 56,012 % | 55,742 % |
| BTC et or en champs séparés | 56,305 % | 55,816 % |
| Calendrier seul en plus de CUT | 55,605 % | 56,109 % |

Le ratio long est à **+0,226 point** face à BTC seul (IC descriptif hebdomadaire [−0,217 ; +0,710]), mais **−0,133 point** face à CUT (IC [−0,912 ; +0,538]). Le TRAIN court donne un chiffre nominal plus haut, sans preuve indépendante ; aucun choix après coup. L’essai couvre mieux l’or pré-PAXG et isole son numéraire par rapport aux mêmes dates, mais ne confirme pas de gain directionnel. La cible reste toujours BTC/USD. Aucune transaction, réserve fermée, aucun cours du miroir ou prédiction individuelle republié.

[Protocole avant analyse](PROTOCOL.md), [code](../../../research/token_grammar/xausyncext_h1_844.py), [Brier, agrégats et empreintes](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/xausyncext_h1_844.py <sortie>`.
