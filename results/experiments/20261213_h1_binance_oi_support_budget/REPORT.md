# H+1 · L’intérêt ouvert a besoin d’un historique continu, pas de cinq bons fichiers

Sur **43 800 origines** et CUT **55,714 %**, on suppose seulement qu’un futur correcteur pourrait modifier une décision lorsque le dernier bloc d'une heure est disponible, avec une heure de marge et sans observations avant le début de la date UTC. On calcule le plafond irréaliste où chaque erreur CUT éligible serait réparée sans nouvelle erreur. Pas de donnée OI téléchargée dans ce cycle, pas de modèle.

| Disponibilité OI | Heures (part) | Erreurs accessibles classe 0 / 1 | Plafond | Gain maximal à récupérer pour 60 % |
|---|---:|---:|---:|---:|
| 5 dates attestées, couverture journalière optimiste | 109 (0,25 %) | 25 / 22 | 55,822 % | Impossible |
| Chaque jour 2021, hypothèse non vérifiée | 8 029 (18,33 %) | 1 883 / 1 814 | 64,166 % | 50,71 % |
| Sept. 2020 à déc. 2021, hypothèse non vérifiée | 10 713 (24,46 %) | 2 396 / 2 470 | 66,828 % | 38,56 % |

Pour les ratios, retirer le 31/12/2021 parce qu'ils manquent sur toute la journée : 88, 8 008, 10 692 heures ; plafonds 55,794 %, 64,138 %, 66,800 %. La qualification initiale trouve aussi un trou de cinq minutes dans l’OI sur ce jour ; le premier scénario reste donc une **borne optimiste**, pas un compte de couverture effectivement exploitable.

Ces plafonds ne montrent pas que l’OI sait reconnaître les erreurs. Ils motivent seulement la vérification d’une archive **continue** et de la disponibilité de `create_time`, qui n’est pas une heure de réception. Ne pas traiter les cinq fichiers comme un ensemble test suffisant. Deux relectures CPU identiques. [Protocole](PROTOCOL.md) · [Code](coverage.py) · [Qualification et conditions Binance Vision](../20261211_world_binance_metrics_first/REPORT.md). Usage de recherche non commerciale, aucune redistribution par cas, aucun compte, ordre ou réserve.
