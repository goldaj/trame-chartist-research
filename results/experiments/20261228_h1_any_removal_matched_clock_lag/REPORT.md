# ANY et horloge retardée à durées identiques — H+1

**Verdict : pas de gain robuste.** 18 évaluations, 62500 fixtures, 375000 vérifications préfixe/réflexion, 16 SHA, 8749 TRAIN. [Protocole](PROTOCOL.md) gelé dans `e4a92952d3dff3998f37544f8a3c97e6838a2135`, [code](run.py), [agrégats](metrics.json). 3563 événements EXACTEMENT appariés par longueur et décalage d'une unité, après réinitialisations aux deux interruptions du corpus.

| DEV | N | LAST | ANY | MAX | CLOCK-LAG | TOKEN-LAG | ANY≠CLOCK / CLOCK≠TOKEN |
|---|---:|---:|---:|---:|---:|---:|---|
| 2019AugSep | 1453 | 54.907 | 54.896 | 54.844 | 54.458 | 55.430 | 930/778 |
| 2019NovDec | 1453 | 57.060 | 57.149 | 57.346 | 56.406 | 57.142 | 961/837 |

BA en %, supports communs. ANY vs CLOCK-LAG +7/+11 nettes (77/81 changements), bornes −0,425/−0,102 pp; aucune attribution robuste au calendrier véritable. ANY vs LAST −1/+1 nette; MAX −1/+4. Le TOKEN-LAG, utilisant token précédent, +7/+1 nettes vs LAST, borne +0,144 pp sur première fenêtre mais −0,342 sur seconde. Il dépasse CLOCK-LAG (+15/+11 nettes) malgré une fraîcheur de contenu moindre. LENGTH/EMIT/FIX4 exact LAST sur2906. Les témoins horaires sont décalés d'une unité, les durées sont exactes pour chaque paire, le nombre par DEV peut différer d'une fermeture aux bords. 

Le décodeur ne profite pas de la frontière véritable de manière stable. C'est un contrôle causal utile pour d'autres parsers, non une nouvelle preuve de prévision. Cohortes réutilisées, CUT non apparié, réserve fermée, aucune promotion.
