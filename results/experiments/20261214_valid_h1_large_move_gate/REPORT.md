# VALID · Prévoir l’amplitude horaire ne suffit pas à choisir le sens

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

26 254 origines TRAIN et 8 760 par année de suivi. L’étiquette auxiliaire est un mouvement absolu d’au moins `log(1,003)`, distincte du signe. Les données du modèle s’arrêtent une heure avant l’origine et le seuil du « quartile à risque » ne bouge pas après TRAIN. Le contrôle causal UTC passe.

| Test | Grand mouvement sur la grille | Grand mouvement parmi les retenus | AUROC modèle / vol. 4 h | Brier modèle / constante |
|---|---:|---:|---:|---:|
| 2020 | 44,53 % | 71,56 % (900 heures retenues) | 0,679 / 0,642 | 0,22830 / 0,25126 |
| 2021 | 62,09 % | 76,32 % (2 044) | 0,615 / 0,574 | 0,23501 / 0,24758 |

**La détection du risque de mouvement se transfère, pas le choix de direction.** Dans les heures retenues et en désaccord CENSOR, la règle dispose de 170 erreurs réparables contre 167 bonnes décisions CUT qu’une bascule détériorerait en 2020, puis 368 contre 359 en 2021. Elle couvre 11,27 % puis 24,95 % des corrections, contre 10,06 % et 23,73 % des désaccords : faible enrichissement, pas de règle à adopter. Même la connaissance fictive de l’amplitude finale ne concentre pas nettement la masse de réparations dans ce diagnostic descriptif : 41,31 % contre 42,76 % de couverture, puis 60,61 % contre 60,33 %. Ce n’est pas un énoncé sur tous les menus d’experts.

Aucune stratégie directionnelle n’est ajustée ou promue ; pas d’accès à la réserve ni de cas individuel. Le modèle d’amplitude est validé uniquement dans ces suivis historiques et ne vaut pas résultat à 60 % en direction. Rejeu avec les gels CUT/CENSOR et les minutes Bitstamp épinglées.
