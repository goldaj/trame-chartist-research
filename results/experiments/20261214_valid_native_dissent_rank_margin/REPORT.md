# VALID : la marge des votes dissidents ne sépare pas les bonnes corrections

Sélecteur libre de changer **à chaque origine**. 7 experts H+1 et 5 J+1, validés manuellement au seuil natif ; mêmes fenêtres MONITOR 2019–21 de 26 279 heures / 1 095 jours. Les rangs sont calculés avec 2017–18 uniquement. Parmi les origines d'évaluation, 18 673 heures / 737 jours permettent de contredire le repère.

| Score équilibré | H+1 | J+1 |
|---|---:|---:|
| CUT/TWIN | 55,964 % | 55,062 % |
| Signature seule | 55,785 % | 53,314 % |
| Avec rang de marge du repère | 55,740 % | 53,271 % |
| Avec rang médian des dissidents | 55,785 % | 53,314 % |
| Avec les deux rangs | 55,736 % | 53,245 % |

Le rang dissident réduit à peine le Brier sur désaccords (0,247088→0,247071 H+1 ; 0,252975→0,252908 J+1). Les deux rangs, ensemble, baissent davantage le Brier H+1 mais détériorent les décisions : **341 réparations et 406 dommages**. IC95 % par blocs mensuels du différentiel contre CUT : **[−0,443 ; −0,007] point**. J+1 : 77 réparations et 93 dommages ; IC **[−4,059 ; +0,509] points**. Ne pas promouvoir. Les marges de ces modèles ne suffisent pas à révéler où le bon expert change ; ce résultat ne borne pas les variables externes causales.

Rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python replay.py RACINE REGISTRE.json SEUILS.json` avec NumPy/scikit-learn. [Registre gelé](../20261214_valid_oracle_first_frozen_pool/registry.json), [seuils manuels](../20261214_valid_oracle_native_schema_inventory/verified_thresholds.json). Empreinte SHA-256 de la carte utilisée : `2d27638430d185492e9c7b063eaa3ba6206be5ccf414b0f9eed93fc3531823bd`. Ce menu est plus petit que l'oracle des 491 branches, et n'est pas comparable à son plafond. Aucun accès à la réserve ni export de prédictions unitaires.
