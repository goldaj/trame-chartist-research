# H1-421 NESTEDCHILD — une heure déclenche une grammaire à la minute

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/nestedchild_h1.py) · [Agrégats](metrics.json)

Le parent arme la sous-lecture seulement si la dernière bougie clôturée contredit les trois précédentes. L'enfant ne reçoit que des rendements arrivés après cette frontière, jusqu'à deux minutes avant l'origine. Sur 43 056 origines ajustées, 23 115 activations réelles contre 23 112 pour le témoin d'une semaine : fréquences presque appariées. Dernier fragment de 7,21 minutes en moyenne, âge ouvert de 3,30 minutes.

| Bras sur 43 800 origines | Précision directionnelle équilibrée |
|---|---:|
| CUT | 55,714 % |
| Enfant adaptatif partout | 55,672 % |
| Enfant fixe, parent réel | 55,636 % |
| Enfant adaptatif, parent retardé | 55,634 % |
| Enfant adaptatif, parent réel | 55,605 % |
| Parent seul | 55,599 % |

Emboîté moins CUT : −0,109 point (IC95 mensuel [−0,197 ; −0,023]), 321 réparations et 370 dégradations. Face au parent seul : +0,006 point (IC [−0,057 ; +0,071]), et sous les témoins. 0,987244 bit/origine contre 0,987349 pour CUT, le parent seul est descriptivement meilleur sur ce score aussi. Aucun gain du choix d'ouverture ou du découpage enfant dans ce test. Ne pas déplacer la garde ou le seuil sur le même lot.

Bitstamp 2017–21, sources minute épinglées au manifeste, deux répétitions exactes ; 20 h embargo, 720 TRAIN minimum, 2 000 rééchantillonnages mensuels (seed 20261207), aucune réserve. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/nestedchild_h1.py exotic421/a`.
