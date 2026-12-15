# H1 — Pondérer le tiers des fortes amplitudes passées ne bat pas CUT

Le seuil d’amplitude absolue **0,5136 %** est le tercile supérieur de 26 279 cas éligibles d’entraînement avant 2020. Il ne sert qu’à pondérer les réponses après clôture, sur 30 jours glissants ; aucune cible future n’est filtrée. Même représentation de récurrence, même fenêtre et même seuil CUT.

| Précision directionnelle équilibrée | 2020, 8 760 h | 2021, 8 760 h |
|---|---:|---:|
| CUT local | **56,830 %** | **53,807 %** |
| En ligne, poids égaux | 56,504 % | 53,624 % |
| En ligne, poids double pour le tiers des grandes amplitudes | 56,659 % | 53,555 % |
| En ligne, poids double pour les autres | 56,401 % | 53,655 % |
| Poids double pour les grandes, modèle figé | 56,644 % | 53,710 % |

Le candidat principal répare 367 puis 378 erreurs, mais en introduit 381 puis 402. Il gagne 0,155 point directionnel contre poids égaux en 2020 et perd 0,069 en 2021 ; le Brier est plus mauvais que CUT dans les deux années, et les IC de Brier face à la pondération uniforme franchissent zéro. Dans les deux horizons, ces essais ne donnent donc pas de raison de renforcer systématiquement les seuls gros mouvements déjà observés. Ici la fréquence des amplitudes au-dessus du seuil passe de 2 255 à 3 695 heures d’une année à l’autre : même seuil de TRAIN, composition différente.

Mutation causale d’une réponse et de son poids vérifiée, pack et base épinglés, réserve fermée. Rejeu un fil sous verrou H1 : `PYTHONPATH=. python check.py parent_D1.py base.py`. [Parent quotidien](../20261215_d1_prequential_outcome_amplitude_weights/check.py) · [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
