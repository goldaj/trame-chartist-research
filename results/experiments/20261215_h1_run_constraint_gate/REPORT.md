# H+1 · Les coupes anticipées par contrainte ne battent pas CUT

Sur 17 519 heures appariées, contraindre les répétitions rend le signal beaucoup plus rare que l'enveloppe sans contrainte. Il se casse souvent juste après avoir émis. Même s'il reconnaît assez souvent le signe total du mot *qui se termine avant la prévision*, il ne prédit pas mieux l'heure suivante.

| Bras | Émissions 2020/21 | H+1 2020 | H+1 2021 |
|---|---:|---:|---:|
| CUT | — | **56,82 %** | **53,81 %** |
| Enveloppe libre | 3 590 / 3 969 | 52,58 % | 52,80 % |
| Interdit deux fois le même symbole non nul | 763 / 854 | 56,25 % | 53,32 % |
| Interdit deux fois le même signe non nul | 105 / 109 | 56,65 % | 53,77 % |

La règle de symbole est violée *après* l'émission dans 249/763 et 314/854 cas. Chez la règle de signe, 49/105 puis 55/109. Elles donnent le mauvais signe du mot codé dans 16/25 et 12/5 cas par année respectivement. Peu de nouveaux fronts sont strictement absents du témoin : signe 18/8, symbole 74/76. Le meilleur bras contraint reste sous CUT et ne réduit pas le Brier. L'écart entre les deux bras contraints et le témoin libre n'isole pas un bénéfice de la syntaxe : le nombre de bascules varie beaucoup. Aucun résultat ne justifie de réajuster cette contrainte sur 2020–21.

Les six pas correspondent à des sommes de deux rendements intra-M5 (pas à six différences directes de clôtures). Médiane TRAIN 13,99 pb sur 26 277 fenêtres complètes, dernière clôture t−5 min. Fixtures d'horloge, mutation hors fenêtre et contrôle exhaustif du GRAM conformes. Aucun accès à la réserve ni export des prévisions unitaires. Rejeu `python check.py <archives M1> <CUT> <code des duels demi-heures> <code GRAM>` avec [les scripts épinglés](check.py). [Protocole](PROTOCOL.md) · [Métriques et IC](metrics.json).