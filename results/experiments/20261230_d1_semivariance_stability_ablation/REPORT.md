# J+1 — le soutien temporel ne suffit pas à transporter la semi-variation

[Protocole avant calcul](PROTOCOL.md), révision `bb5f76f2485a9a713a29818b3ea2a57a69dbf4b4` · [Code](run.js) · [Métriques et attribution par cellule](metrics.json). 72/72 BA du parent reproduites, 60 nouveaux scores (132 total). 1 875 fixtures parent, 116 préfixes des codes, 840 contrôles de préfixe des portes (réponse courante inversée), recomposition exacte de toutes les R/D et delta de BA par cellule, deux replays identiques 3,481/3,570 s, FNV64 `d7e4868192a602c2`. Source et six fenêtres inchangées, aucune période réservée.

## Q puis Q-HALF

| Fenêtre | Parent Q | Q support | Q accord CAL | Q accord moitiés | Q deux accords | Q placebo | Parent Q-HALF | H support | H accord CAL | H accord moitiés | H deux accords | H placebo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 55,259 % | 55,259 % | 47,464 % | 48,262 % | 44,059 % | 48,262 % | 49,426 % | 49,659 % | 48,395 % | 45,437 % | 45,437 % | 48,562 % |
| 2016 | 47,225 % | 47,225 % | 47,225 % | 46,932 % | 46,932 % | 49,222 % | 45,696 % | 45,531 % | 44,414 % | 48,278 % | 46,905 % | 45,119 % |
| 2017 | 53,679 % | 53,679 % | 53,139 % | 53,139 % | 53,139 % | 53,785 % | 54,708 % | 56,368 % | 53,648 % | 54,938 % | 53,403 % | 57,149 % |
| 2018 | 54,103 % | 54,103 % | 55,130 % | 54,103 % | 55,130 % | 55,130 % | 48,106 % | 48,459 % | 50,715 % | 52,416 % | 54,672 % | 51,542 % |
| 2019 | 52,849 % | 52,849 % | 52,849 % | 52,747 % | 52,747 % | 53,148 % | 55,307 % | 54,975 % | 53,444 % | 52,765 % | 52,248 % | 50,072 % |
| 2020–21 | 55,890 % | 55,890 % | 55,890 % | 55,890 % | 55,890 % | 55,890 % | 51,135 % | 51,665 % | 51,665 % | 54,944 % | 54,944 % | 56,176 % |

**2019 :** le parent Q-HALF 55,307 % avait 100 R/79 D contre LAST. Double support seulement 54,975 % (87R/67D, borne +0,113 LAST mais −0,616 COUNT8). Accord CAL : 53,444 % (60R/47D, b+0,733 LAST mais −2,157 COUNT8), et deux accords 52,248 % (52R/43D). La condition retire donc aussi des réparations. Ce ne sont pas des gains validés sur un autre lot.

**2020–21 :** Q conserve exactement ses décisions sous tous les filtres même quand la couverture descend de 731 à 456 : les portes ferment seulement des cellules sans différence face à LAST. Q-HALF, deux accords, remonte de 51,135 à 54,944 % (87R/92D, 427 origines admises) contre LAST 57,362 %, borne −5,206 points. Le placebo est à 56,176 % (8R/19D) mais −2,325 LAST ; le nombre de portes diffère et il n'est pas un témoin apparié d'activation.

La recomposition montre pourquoi la stabilité de la décision seule est insuffisante. Sur 2019, neuf cellules changent de direction ; la cellule 24 (code `16*LASTbrut + 4*Qpremière moitié + Qseconde moitié`) fournit 15 corrections classe 0/7 dommages classe 1, contribution +2,376 pp, gardée par les deux accords. La cellule 8, +1,531 pp, est supprimée par le CAL réel. Sur 2020–21, six cellules changent ; **la cellule 26, confirmée par TRAIN entier, les deux moitiés (78/137,87/128) et CAL (21/32), produit 56 corrections classe 1 et 68 dommages classe 0, contribution −3,175 pp**. La porte ne détecte pas ce renversement de l'utilité. Les cellules changées des deux fenêtres n'ont que le code 5 en commun ; cette cellule change de sens par rapport à LAST ajusté (0→1 en 2019 puis 1→0 en 2020–21), puisque les votes sont réajustés par fenêtre ; ne pas sélectionner après coup ces identifiants. Le bilan en classe pondérée n'est pas le simple compte net des R/D.

13/60 bornes positives LAST, une seule pour les deux références, **placebo Q-HALF 2017 à 57,149 %** (b+0,333 LAST, +2,259 COUNT8), aucune des 48 lectures non placebo ; **0/60 ≥60 %**. Aucune promotion. Écarter une correction seulement parce que son support diminue n'est pas une solution générale ; à score identique, la diversité des informations doit être quantifiée avant choix. Ne pas retoucher les portes ou les cellules selon MONITOR.
