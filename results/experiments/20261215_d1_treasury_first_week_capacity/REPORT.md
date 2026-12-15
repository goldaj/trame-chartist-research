# J+1 — Le potentiel autour des adjudications n’est pas spécifique aux annonces

Repère TWIN local : **55,698 %** de précision équilibrée sur 365 cibles UTC de 2021. Avec les réponses connues, le plafond ci-dessous corrige toutes les erreurs TWIN dans la fenêtre et n’altère aucune autre prévision.

| Fenêtre par diffusion | Dates au total | Erreurs TWIN | Plafond réel | Témoin −7 j | Témoin +7 j |
|---|---:|---:|---:|---:|---:|
| 1 jour | 12 | 3 | 56,53 % | 57,05 % | 56,53 % |
| 3 jours | 36 | 13 | 59,27 % | 60,07 % | 58,99 % |
| 7 jours | 84 | 38 | 66,14 % | 66,37 % | 64,72 % |

Dans la fenêtre de trois jours, il manquerait **au moins trois autres corrections parfaites hors fenêtre**. Le plafond à sept jours dépasse 60 %, mais couvre 23,0 % de l’année et le témoin une semaine plus tôt fait aussi bien. Sur douze publications, on ne doit pas interpréter ce plafond comme la preuve qu’une information nouvelle prédit la direction. Le bootstrap mensuel donne +8,85 à +12,20 points (P05–P95) pour ce plafond à sept jours et ne constitue pas un intervalle de performance prévisionnelle. L’[homologue H+1](../20261215_h1_treasury_fresh_event_budget/REPORT.md) ne pouvait jamais atteindre 60 % dans ses fenêtres de 24 h.

Précontrôle UTC passé, y compris les exemples de changement d’heure et le rejet d’une heure manquante. Les masques sont disjoints et dérivent de l’horodatage seul. Pas d’ajustement, ni de score inédit exploitable, ni de réserve. Le prochain test utile porterait sur le contenu mesuré par rapport à une attente disponible avant l’annonce, sur plusieurs années, pas sur un allongement choisi après observation. Rejeu sous verrou et un fil : `PYTHONPATH=. python check.py index.json daily39/private_predictions.npz` (index WORLD et pack épinglés). [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
