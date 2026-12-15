# H1 — L’adjudication fraîche ne peut pas combler le plafond à elle seule

Sur 8 759 origines horaires BTC de 2021 avant réserve, **CUT = 53,813 %** de précision équilibrée (score local, pas la référence pluriannuelle). Si un sélecteur connaissant la réponse réparait chaque erreur dans la fenêtre et ne changeait aucune autre prévision :

| Heures après chaque diffusion | Origines | Erreurs CUT réparables | Gain maximal (points) | Témoin +7 jours (points) |
|---:|---:|---:|---:|---:|
| 1 | 12 | 5 | +0,057 | +0,103 |
| 3 | 36 | 14 | +0,160 | +0,239 |
| 6 | 72 | 28 | +0,319 | +0,398 |
| 24 | 288 | 128 | +1,459 | +1,565 |

Même avec les réponses, **55,273 %** au maximum dans la version 24 h. Intervalle descriptif de rééchantillonnage mensuel (P05–P95) pour ce gain oracle : +1,378 à +1,541 point. Le témoin à même heure sept jours plus tard offre davantage de corrections dans toutes les fenêtres ; cela ne démontre ni présence ni absence d’un signal dans le *contenu*. La version 24 h ne couvre que 3,29 % des origines et douze diffusions, pas 288 événements indépendants. Garder la source comme composante d’un panier plus large ou comme état plus long, pas comme unique correction à chaud. Aucun modèle, aucun seuil ajusté, aucune ouverture de réserve.

Rejeu : `python check.py index.json exotic54/private_predictions.npz` avec l’[index WORLD](../20261215_world_treasury_ten_year_2021_index/metrics.json) et le pack local CUT épinglés. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
