# VALID · La volatilité BTC réalisée ne guide pas la sélection

Même menu 4 experts, choix possible à chaque heure/jour, **19 591** heures éligibles et **799** jours sur 2019–21. Toutes les métriques ci-dessous incluent les origines où la référence est conservée.

| Bras | H+1 | J+1 |
|---|---:|---:|
| CUT/TWIN | 55,964 % | 55,062 % |
| Signature + marge | 54,005 % | 52,572 % |
| Ajout de la volatilité contemporaine | 53,887 % | 51,246 % |
| Même ajout, retardé d’une semaine | 53,958 % | 52,587 % |
| Oracle sur le même support | 89,226 % | 88,211 % |

Le ratio utilisé est exactement `ln(7 × somme(r²,24h) / somme(r²,168h))`, avec énergie positive moins négative divisée par l’énergie totale sur 24 h. Ces informations sont indépendantes des labels et votes dans leur calcul, mais pas économiquement indépendantes de BTC. H+1 AUC de correction **0,5364**, inchangée vs témoin ; J+1 AUC **0,4714**, plus faible. Aucun gain du routeur ; les marges seules n’avaient déjà pas suffi. Précontrôle UTC indépendant réussi. Réserve 2022–26 intacte. Rejouer `python run.py RACINE_ARTEFACTS REGISTRY_JSON MAP_JSON`.
