# D1 — Petit gain interne avec l’amplitude, non confirmé

Un arbitre gelé apprend sur **651 jours hors sous-pli anciens**, dont 326 désaccords, et est évalué sur **731 jours 2015–16**, dont 349 désaccords. **Il ne s’agit pas du panel de référence 2017–21**. Les deux portes changent exactement 46 décisions chacune, toutes de hausse vers non-hausse, à plafond d’intervention commun et sans recalage.

| Bras sur 2015–16 | Précision équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| Additif (repère de ce lot) | 47,844 % | 0,253003 | — |
| Mot de trois signes en permanence | 48,264 % | 0,250684 | 175 / 174 |
| Orientation seule | 47,844 % | 0,253003 | 0 / 0 |
| Porte confiance | 48,684 % | 0,252727 | 24 / 22 |
| Porte amplitude passée | **49,511 %** | 0,252104 | **27 / 19** |

Écart amplitude−repère **+1,667 point**, IC mensuel interne [−0,635 ; +3,988] ; amplitude−confiance **+0,827 point**, IC [−0,826 ; +2,727]. Le Brier du dictionnaire direct est meilleur que les deux portes. La règle a sélectionné une meilleure sous-liste sur ce lot, mais l’écart reste compatible avec zéro, agit dans un seul sens et ne démontre ni robustesse ni 60 %. Ne pas ajuster de nouvelles médianes sur ce lot pour l’améliorer. Comparer à un témoin historique à même quota et autre période selon un plan séparé si la piste est conservée.

[Protocole préalable](PROTOCOL.md) · [Code](run.py). Deux sorties exactes, invariance du choix aux étiquettes tardives et quota causal vérifiés. Les performances sont internes à TRAIN, sans modification de TWIN (54,521 % sur son panel usuel). Aucun prix, vecteur individuel ni réserve ouverte.
