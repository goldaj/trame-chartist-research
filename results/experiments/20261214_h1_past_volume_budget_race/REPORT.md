# H+1 · Un budget de volume change presque tous les premiers passages, sans améliorer CUT

Sur les **8 759 heures admissibles en 2021**, 5 045 ferment avec le budget de volume préparé à mi-heure, contre 8 609 pour le simple quota et 4 970 après rotation du volume. La date ou le signe du token diffère du quota sur **8 410 heures (96,0 %)**, mais les signes ne s'opposent que sur **1 473**. Les deux critères ne sélectionnent pas des durées comparables. L'oracle de la différence large couvrirait 3 884 erreurs et plafonnerait à **98,163 %** avec la cible : il formalise seulement que le masque touche presque tout le lot, pas une piste à 98 %.

| Variante | Équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| CUT (8 760 h) | 53,807 % | 0,24822047 | — |
| Budget de volume | 53,761 % | 0,24820838 | 27 / 31 |
| Quota de 15 minutes | 53,738 % | 0,24820847 | 11 / 17 |
| Volume tourné | 53,748 % | 0,24819978 | 32 / 37 |

Aucun bras ne bat CUT. Le volume tourné donne le meilleur Brier, sans amélioration directionnelle, et le budget authentique a un intervalle contre CUT **[−0,229 ; +0,125] point**. Pour isoler le rôle de l'ordre, il faudrait comparer sur mêmes durées ou séparer seulement les changements de signe, pas invoquer l'oracle des durées. Le « signe volume » provient de la variation du dernier prix, pas du côté initiateur d'une transaction.

Entraînement sur 8 757 origines en 2020, conservation exacte de CUT hors fermeture et sur l'heure sans source, fixtures de silence et de trou passées. Pas de prix ni de prévisions par cas, réserve fermée. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
