# Plafond état+mois COUNT : contrôle de capacité conditionnel

[Protocole](PROTOCOL.md) gelé au commit c0b3f96ded09199f355eec75d73630e338dfa92c. 7 scores et 2 plafonds reproduits, 16 SHA, 731 mêmes jours, 2000 permutations diagnostiques. Fixtures PASS : P(X,Y) et plafond statique exactement conservés en entiers, mêmes groupes état×mois.

Oracle statique 59.495 %, état+mois 64.106 %, delta **+4.612 pp** (tous optimisés sur les réponses, non causaux).

| Contrôle Y au sein de chaque état | Médiane delta | 95e centile | p empirique unilatéral |
|---|---:|---:|---:|
| PERMUTE | 5.289 pp | 6.466 pp | 0.849 |
| ROTATE | 5.059 pp | 5.865 pp | 0.822 |

**Le gain d'oracle mensuel réel est inférieur à la médiane des deux nulls.** Le simple ajout d'une partition plus fine, même avec association globale état/cible conservée, suffit à produire couramment un oracle nominal plus élevé. Pas d'indication ici que le calendrier fournisse une variation conditionnelle au-dessus de la capacité additionnelle. Ni permutation ni rotation ne préservent toutes les dépendances communes ; l'échangeabilité n'est pas établie, donc aucune preuve de stationnarité ou d'absence de signal. Ne pas traiter 64,106 % comme un gain détectable, ni sélectionner le mois. [Agrégats](metrics.json), [code](run.py), aucun prix/poids/cas publié, réserve fermée.
