# VALID · Garder le dénominateur PAXG préserve l’information, pas forcément le modèle

| Bras apparié | H+1 | J+1 |
|---|---:|---:|
| CUT/TWIN | **53,813 %** | **55,838 %** |
| BTC/ETH directs | 53,667 % | 54,996 % |
| PAXG seul | 53,846 % | 54,691 % |
| Trois rendements directs | 53,659 % | 50,867 % |
| Deux ratios seuls | 53,829 % | 50,109 % |
| Ratios + dénominateur PAXG | 53,658 % | 50,598 % |
| Après reconstruction des trois rendements | 53,659 % | 50,867 % |

Le contrôle reconstruit les probabilités à 1e−8 et **aucune direction ne change**. En revanche introduire les mêmes informations dans un repère différent change **16** décisions H+1 et **1** J+1, sans ajout de données : la pénalité agit sur des colonnes différentes. Un écart de score ne prouve donc pas que le changement de numéraire apporte une source nouvelle. Aucun gain robuste vs CUT/TWIN. Supports 8 742 heures et 357 jours 2021 ; TRAIN limité par le PAXG (2 919 heures, 116 jours), pas un test de l’or physique. `python run.py RACINE_ARTEFACTS ZIP_BTC ZIP_ETH_2020 ZIP_ETH_2021 ZIP_PAXG ZIP_ETH_JUIL2021`. Réserve intacte.
