# VALID · Trois familles différentes ne suffisent pas à diversifier les bonnes corrections

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

Sur **1 826 clôtures 2017–21**, les têtes natives OILSYNC, SWITCHBACK et ARCBEND reproduisent 75, 285 et 9 décisions changées. Ensemble, elles contestent TWIN 331 fois, dont 37 par au moins deux experts. Elles corrigent exclusivement 15, 126 et 0 erreurs respectivement : le mécanisme de courbure est distinct mais n’ajoute aucune réparation unique ici.

Le plafond d’un arbitre qui connaît les réponses vaut **62,852 %**, contre **63,149 %** pour la médiane des rotations conjointes par mois et direction de TWIN (77,71 % des témoins font au moins aussi bien). En 2021 le plafond descend à **58,974 %** malgré le choix libre par date ; même l’oracle ne permet pas de viser 60 % dans chaque régime avec ce trio. En causal, **majorité 53,953 %, règle au premier désaccord 53,156 %, TWIN 54,521 %**. Le 62,852 % est rétrospectif, pas un score de prévision, et le témoin n’est pas une preuve d’échangeabilité parfaite.

Garder ce trio comme contrôle de diversité nominale ; ne pas le substituer aux experts à réparations complémentaires. Rejeu CPU : `python check.py TWIN39.npz D1_169.npz D1_255.npz D1_266.npz` (empreintes dans le code). Aucun accès réserve 2022–26, aucune prévision individuelle publiée.