# H1 — La cohérence Kraken–Bitstamp réduit les bascules sans confirmer de gain

Modèle KRA-synchro figé (train 2019), grille commune 2020/21, repli sur CUT. Au total CUT fait **55,305 %** ; modèle sans garde **55,194 %**, dernière heure d’accord deux places **55,180 %** (712 réparations, 729 dégâts), et dernière heure d’accord plus au moins 22/24 **55,271 %** (629 réparations, 630 dégâts). Cette dernière règle couvre 14 617/17 519 origines, et sa borne appariée basse à 95 % est de −0,446 point. Son différentiel absolu se trouve aussi dans la plage 5–95 % du témoin à même nombre de bascules mensuelles par direction [−0,217 ; +0,035] point.

En détail, la garde stricte atteint **54,333 %** contre **53,813 %** CUT en 2021, mais **56,230 %** contre **56,819 %** en 2020. L’écart 2021 aux témoins est là, au millième de point près, au voisinage de leur percentile 95 ; ce n’est ni une découverte indépendante, ni un critère pour choisir le modèle. Aucune réserve 2022–26.

Rejeu : `python check.py ETH_H1_PRE2022.csv BITSTAMP_MINUTE_DIR H1_REFERENCE.npz XBT_H1_PRE2022.csv`. Empreintes contrôlées ; agrégats seulement.
