# H1-872 · CURVEPUBLICATION

**Un décalage de 10 jours ne suffit pas à transformer le cache Treasury en historique des chiffres effectivement publiés par H.15.** Pour cinq corrections numériques documentées en février 2019 (trois cellules à 6 mois, deux à 1 an), le cache égale la valeur corrigée dans cinq cas sur cinq, **1 point de base sous l’original**. La [Fed a annoncé ces corrections](https://www.federalreserve.gov/feeds/h15.html) 40 à 42 jours après les dates observées. Sur cet épisode, les cinq valeurs actuelles auraient pu être utilisées avant la date de l’annonce même avec un décalage fixe de 20 jours. À 45 jours, zéro pour ces cinq cellules seulement : ce n’est pas une garantie générale de disponibilité.

| Incident H.15 | État du cache Treasury | Date de l’avis Fed moins date observée |
|---|---|---:|
| 17 septembre 2018 absent de la publication du 18 | Les neuf maturités nominales sont présentes | +2 jours |
| 19 août 2020 décrit comme marché fermé | Les neuf maturités nominales sont présentes | +7 jours |
| 14 avril 2017, valeurs erronées apparues puis à nouveau publiées | Aucune ligne | +11 et +34 jours |
| Février 2019, cinq cellules révisées | Toutes sont les valeurs corrigées | +40 à +42 jours |

Ce rapprochement prouve la différence avec les publications H.15 mentionnées, **pas** la première disponibilité auprès du Treasury. Le 16 h 15 en jours ouvrés annoncé à partir d’octobre 2016 est un horaire nominal, pas un horodatage de réception. Ne ni restaurer les journées omises ni les traiter comme des zéros ; reconstruire les éditions et les dates diffusées avant de tester une grammaire qui dépend de ces maturités comme signal prédictif. On ne déduit rien sur les maturités 2/10 ans des révisions de 6 mois/1 an.

[Protocole](PROTOCOL.md) prépublié (`4b09fac930f4f3b97383c3a38f9eaa0b9d549309`), [code et vérifications](../../../research/token_grammar/curvepublication_h1_872.py), [comptage et empreintes](metrics.json). Deux répliques identiques (`8419163cbaba359484bb9838d422301d19e0dfa75af30a97c96ec99aab15b98f`). Commande : `python -m research.token_grammar.curvepublication_h1_872 treasury_sources SORTIE.json`. Aucun prix BTC lu, aucun fit, aucun ordre, pas de nouvelle grammaire.
