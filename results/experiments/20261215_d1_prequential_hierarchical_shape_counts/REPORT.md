# J+1 — Le compteur hiérarchique n’améliore pas TWIN en réapprenant chaque jour

Huit cellules combinent le côté TWIN, le signe et la largeur du dernier parcours clos. Le seuil de largeur est gelé sur 1 068 cas TRAIN ; le compteur ne met à jour qu’après une vraie réponse UTC.

| Direction | 2020, 366 j | 2021, 365 j |
|---|---:|---:|
| TWIN | 56,65 % | **55,70 %** |
| Compteur par côté seulement | 52,52 % | 53,16 % |
| Huit contextes en ligne | 54,05 % | 54,23 % |
| Huit contextes figés | 53,93 % | 54,37 % |
| Largeur retardée de 7 jours | **57,42 %** | 52,62 % |

Ajouter la forme fait mieux que le compteur limité au côté sur la direction, mais tous les lots restent sous TWIN pour le bras principal. La mise à jour en ligne améliore le Brier contre la version figée en 2020, puis l’aggrave en 2021 (0,25366 contre 0,24892). Le gain de 2020 de la largeur retardée ne se répète pas non plus. Le résultat empêche de conclure qu’un compteur adaptatif sera utile simplement parce qu’il apprend au bon moment ; il n’écarte pas d’autres représentations ou un autre mécanisme d’adaptation.

Même support pour tous ; le modèle de forme répare 36/21 erreurs dans les deux lots mais en crée 47/26. Mutation future, précontrôle UTC et empreintes passés. Réserve fermée. Rejeu un fil sous verrou D1 : `PYTHONPATH=. python check.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
