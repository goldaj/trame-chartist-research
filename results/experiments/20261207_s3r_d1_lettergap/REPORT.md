# D1-350 · LETTERGAP : mieux prévoir la lettre ne prédit pas mieux le BTC du lendemain

Sur **20 604 lettres intrajournalières** de prix-volume, le suffixe des deux lettres immédiatement précédentes prédit la suivante à **24,02 %** contre **21,41 %** pour les seules fréquences et **21,99 %** pour un suffixe retardé. La perte logarithmique passe de **2,852 à 2,708 bits/lettre** (−5,05 %) ; le témoin est à 2,797 bits. Ces scores prédisent une lettre de l’alphabet du jour, pas la direction du jour suivant. Les comptes de lettres sont établis uniquement sur les jours antérieurs admissibles, avec embargo.

| Bras (1 826 jours) | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Inventaire | 54,385 % | 0,247715 |
| Surprise unigramme | 54,334 % | 0,247858 |
| Surprise du suffixe retardé | 53,716 % | 0,248017 |
| Surprise du vrai suffixe | 53,546 % | 0,247891 |

Le vrai suffixe change **148 directions** par rapport à TWIN et perd **0,974 point** (IC mensuel apparié [−2,205 ; +0,203] points). Le résultat ne généralise pas à tous les modèles de langage, mais montre qu’ici le gain symbolique mesuré ne justifie pas de privilégier cette représentation pour J+1. Deux apprentissages distincts : prévision symbolique intra-jour sans labels BTC, puis décodeur direction du lendemain formé sur les surprises historiquement calculables. Aucune exclusion des jours sans ajustement : repli TWIN.

[Code](../../../research/token_grammar/lettergap_d1.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Fixtures de causalité et prédiction sur répétition artificielle ; deux exécutions identiques octet pour octet. Réserve fermée.