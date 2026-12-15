# J+1 — Donner plus de poids aux gros mouvements déjà clos ne reproduit pas de gain directionnel

Les mêmes champs de TWIN et la même fenêtre glissante de 180 jours sont utilisés. L’amplitude réalisée ne sert qu’à donner plus de poids à une réponse **une fois connue**. Aucun filtrage de la cible : 366 jours de 2020 et 365 jours de 2021.

| Direction | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| En ligne, poids égaux | **58,279 %** | 50,736 % |
| En ligne, poids double pour les mouvements >1 % | 56,942 % | 50,174 % |
| En ligne, poids double pour les mouvements ≤1 % | 58,259 % | 51,606 % |
| Poids double pour les grands, modèle figé | 52,928 % | 50,272 % |

Le bras « grands » a un Brier un peu inférieur à celui des poids égaux sur les deux lots (0,23903/0,25522 contre 0,23914/0,25527), mais les deux intervalles appariés incluent zéro et le Brier de TWIN 2021 est meilleur (0,24991). Surtout, doubler les grands mouvements dégrade la direction face aux poids égaux de **1,34 puis 0,56 point**. L’avantage de la mise à jour uniforme en 2020 (**+1,63 point**) disparaît en 2021 (**−4,96**). Il ne justifie ni de privilégier ces jours ni de changer la cible.

En 2020/21, 241/274 mouvements de plus de 1 % sont comptés après clôture, tous les jours restent au score. Précontrôle UTC, empreintes et mutation de réponse ou de poids futurs vérifiés. Réserve fermée, aucun seuil ajusté après résultat. Rejeu sous verrou D1, un fil : `PYTHONPATH=. python check.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
