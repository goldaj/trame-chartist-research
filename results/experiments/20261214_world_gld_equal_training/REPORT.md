# Or · À taille identique, la période d’apprentissage fait déjà la différence

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json) · [Source et horloge](../20261214_world_gld_target_first/REPORT.md)

**Même test : 756 séances GLD de 2019–21.** Les trois blocs anciens sont définis par rang avant lecture du score ; ils se chevauchent et ne sont pas trois réplications.

| Apprentissage | Séances | Modèle simple | + Retour par saut | Borne basse du gain de grammaire |
|---|---:|---:|---:|---:|
| Début ancien (2005–08) | 1 005 | **51,67 %** | 51,96 % | −0,294 pt |
| Milieu ancien (2008–11) | 1 005 | **51,74 %** | 52,18 % | −0,630 pt |
| Fin ancien (2011–14) | 1 005 | **50,54 %** | 50,69 % | −0,624 pt |
| Tout 2005–14 | 2 515 | **51,47 %** | 51,52 % | −1,184 pt |
| Récent (2015–18) | 1 005 | **47,13 %** | 46,77 % | −2,317 pts |

L’avance des trois modèles simples anciens sur le modèle récent reste positive au quantile 5 % apparié (+1,041 / +0,908 / +0,434 pt). Deux blocs anciens plus courts font même mieux en point que l'ensemble 2005–14. **La quantité ne suffit pas à expliquer le premier écart** ; ces périodes ne permettent pas d’isoler quel régime explique le résultat. Cette comparaison au modèle récent, lui-même sous 50 %, ne prouve pas une amélioration généralisable. Les bornes du gain ajouté par la grammaire recouvrent toutes zéro. Le prochain contrôle utile compare la même règle sur GLD et BTC aux mêmes dates (horloge distincte explicitée), puis répète à l’identique sur une autre cible avec historique qualifié, sans réutiliser ce lot pour choisir des paramètres.

Rejouer : `python check.py ARCHIVE_OFFICIELLE_GLD.xlsx` (même version épinglée). Aucun cours ni prévision unitaire publié, réserve fermée.