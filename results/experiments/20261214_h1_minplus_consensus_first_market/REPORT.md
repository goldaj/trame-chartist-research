# H+1 · Le consensus écarte 103 fermetures du témoin simple, sans gain

Sur **8 760 heures de 2021**, le consensus binaire ferme **4 468** fenêtres, contre **4 571** pour un cumul de signes atteignant ±3 puis attendant une minute. Les deux donnent **exactement le même token (pas et signe)** lorsque le consensus ferme. Il écarte en revanche 103 fermetures du cumul et n'en ajoute aucune. Les différences touchent **46 erreurs CUT** ; leur correction parfaite ne porterait le score qu'à **54,332 %** dans ce lot, sans être une prévision.

| Variante | Équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| CUT | 53,807 % | 0,24822047 | — |
| Consensus | 53,462 % | 0,24811413 | 138 / 168 |
| Premier signe | 53,692 % | 0,24822806 | 38 / 48 |
| Cumul ±3 puis délai | 53,473 % | 0,24811737 | 139 / 168 |

La très légère baisse du Brier ne s'accompagne pas de gain directionnel ; l'intervalle de différence consensus−CUT est **[−0,731 ; +0,045] point**. À même masque, la question structurale est désormais de caractériser quand le parseur **refuse** le cumul, pas de réapprendre une tête complexe sur les mêmes données. Pas de promotion. Modèle ajusté sur 8 758 origines 2020, CUT strictement inchangé aux fenêtres ouvertes, réserve intacte. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
