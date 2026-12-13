# J+1 — Retirer l’heure de flux extrême ne rend pas le signal meilleur

Sur **1 075 jours appariés** : **54,083 %** pour le retrait du flux signé maximal, contre **55,222 % TWIN**, **55,174 % flux agrégé** et **54,457 %** si l’on retire plutôt l’heure au plus gros volume. Écart face à TWIN −1,139 point, IC95 % par blocs [−3,725 ; +1,366] ; 184 décisions changées. Le Brier est aussi dissuasif (0,247688 contre TWIN 0,247381 et agrégé 0,247098).

Les deux retraits sélectionnent des heures différentes dans 915 des 1 562 origines communes TRAIN/MONITOR. Après retrait le signe demeure dans 1 354 cas. C’est une modification réelle des champs, pas un avantage de prédiction. TRAIN 487 jours, 53 archives publiques épinglées ; 56 lignes horaires invalides ou inactives écartées avant les jointures. Précontrôle UTC sur trois cas et rejeu des agrégats identique. Ce flux agrégé n’est ni un carnet ni une observation de la réception des ordres et ne conclut rien pour une autre source.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Mesures et empreintes](metrics.json). Réserve fermée.
