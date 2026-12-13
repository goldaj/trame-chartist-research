# D1 · Croiser GLI et intérêt ouvert : la couverture vérifiée ne suffit pas

1 826 origines 2017–21, TWIN **54,521 %**. Un jour de données OI et une journée de marge avant l’origine. Quatre des cinq fichiers datés restent dans la cohorte avec ce décalage. Tous les nombres d’erreurs ci-dessous désignent des erreurs TWIN accessibles **si** le canal couvre l’origine. Les plafonds supposent des corrections parfaites, pas un modèle.

| Fenêtres GLI / scénario OI | Erreurs GLI | Erreurs OI | En commun | Erreurs distinctes de l’union | Plafond de l’union |
|---|---:|---:|---:|---:|---:|
| 7 j / dates OI attestées | 32 | 2 | 0 | 34 | 56,394 % |
| 30 j / dates OI attestées | 136 | 2 | 0 | 138 | 62,148 % |
| 7 j / OI continu hypothétique | 32 | 213 | 14 | 231 | 67,115 % |
| 30 j / OI continu hypothétique | 136 | 213 | 61 | 288 | 70,242 % |

Dans le scénario le mieux vérifié (dates attestées, disponibilité supposée), OI ajoute seulement **une erreur de chaque classe** au calendrier GLI, soit **+0,110 point** d’oracle. Le seuil 60 % dépassé dans l’union à 30 jours vient en quasi-totalité de la largeur du calendrier : GLI seul plafonne à 62,038 % sur ces fenêtres. Le scénario continu à 30 jours ajoute 152 erreurs hors GLI (56 classe 0, 96 classe 1), gain idéal marginal +8,204 points. Ce résultat mesure l’intérêt de **qualifier la continuité** de la source, pas un pouvoir de discrimination documenté. Les deux sources ne sont pas indépendantes simplement parce que leurs jours diffèrent.

[Protocole avant calcul](PROTOCOL.md) · [Code](coverage.py). Aucun fit ni fichier de valeur supplémentaire téléchargé. Deux sorties identiques. Réserve fermée, aucune prévision individuelle publiée.
