# D1 · Le plafond autour du NFCI ne dépasse pas celui des dates voisines

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Horloge WORLD](../20261215_world_nfci_release_calendar/REPORT.md). TWIN = **54,521 %** sur les 1 826 origines D1. L’oracle corrige toutes les erreurs TWIN dans les jours activés, sans connaître aucune valeur du NFCI et sans en créer.

| Premières origines après édition | Jours / erreurs TWIN | Plafond réel | Plafonds décalés −2 / +2 jours | Part des erreurs pondérées à réparer pour 60 % |
|---|---:|---:|---:|---:|
| 1 | 260 / 114 | 60,691 % | 61,181 / 61,336 % | 88,80 % |
| 2 | 519 / 228 | 66,726 % | 67,876 / 67,684 % | 44,89 % |
| 3 | 778 / 359 | 73,541 % | 74,046 / 74,481 % | 28,81 % |

Le jour unique recouvre environ 14 % du panel. À la moitié du poids réparable, il ne pourrait atteindre que **57,606 %**, même sans nouvelle erreur. Chaque placebo a un plafond plus haut que celui des vraies dates à durée comparable. Les témoins à un ou deux jours ne recouvrent pas la fenêtre réelle ; à trois jours ils partagent environ un tiers de ses origines, donc ne sont pas indépendants. Les plafonds croissent largement avec la couverture. Cela ne réfute pas l’intérêt de la **valeur ou de la révision** de l’indice, que ce test ne lit pas.

Calendrier de groupe ALFRED et heure de publication conventionnelle, pas réception. Précontrôle UTC local exécuté. Rejeu `python check.py release_dates_221.txt TWIN_NPZ`. Aucun prix, prévision par cas, ou accès réservé.
