# VALID · EUR/USD ne départage pas durablement le trio BTC J+1

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

57 désaccords d’ajustement en 2019. Sur 366 puis 365 origines, 248 puis 249 offrent les deux lectures FX, et 41 puis 24 sont en désaccord. Les modèles et leur règle de repli sont identiques dans toutes les comparaisons.

| Routeur | 2020, grille entière | 2021, grille entière | 2020, support FX commun | 2021, support FX commun |
|---|---:|---:|---:|---:|
| TWIN sans routeur | 56.652 % | 55.698 % | 57.487 % | 59.094 % |
| Contexte de TWIN seul | 57.257 % | 53.945 % | 58.266 % | 56.502 % |
| Ajout rendement EUR/USD signé | 56.783 % | 53.691 % | 57.581 % | 56.134 % |
| Ajout rendement et amplitude | 57.580 % | 53.410 % | 58.756 % | 55.721 % |
| Témoin EUR/USD décalé à J−7 | 58.548 % | 54.520 % | 60.227 % | 57.351 % |
| Oracle avec réponses, non causal | 62.550 % | 57.877 % | 66.203 % | 62.287 % |

Le **60,227 %** est obtenu par le témoin retardé sur le **sous-ensemble de couverture 2020**, pas sur la grille cible. Sur la grille entière : 58,548 %, puis 54,520 % en 2021, et delta bas négatif même sur le sous-ensemble 2020 (−0,529 point face à TWIN). Le témoin à égalité du nombre de bascules le reproduit ou le dépasse dans 34,28 % des tirages 2020. Ni le 60 % ni un effet FX durable ne sont établis.

Le rendement signé et son amplitude font cinq corrections et treize nouvelles erreurs en 2021, contre 18 et 13 en 2020. Ajoutées au contexte simple, elles détériorent son AUROC sur les deux périodes ; aucun choix du bras retardé permis après lecture des résultats. L’oracle individuel de 2021 ne dépasse même pas 60 % sur la grille entière. Les ancres sont éligibles selon le même contrat causal, mais le rythme du marché change la composition du lot FX. Aucune réserve ni ordre. Rejeu avec les quatre gels privés du trio, puis le dossier des trois archives HistData.
