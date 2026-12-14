# VALID : exiger l’accord temporel évite des erreurs, mais ne franchit pas le repère

Sélection autorisée à chaque origine. Sur **26 255 heures / 1 095 jours** communs, les têtes 2017 et 2018 se contredisent sur **2 050 heures et 301 jours** parmi les origines avec une option dissidente (10,02 % / 29,22 %). Identique définition de la cible et même menu de 235/209 voix.

| Règle de sélection | H+1 | J+1 |
|---|---:|---:|
| CUT/TWIN | 55,962 % | 55,062 % |
| Tête 2017 | 55,480 % | 53,611 % |
| Tête 2018 | 55,831 % | 52,463 % |
| Ajustement TRAIN commun | 55,749 % | 54,289 % |
| Moyenne des deux têtes | 55,774 % | 54,418 % |
| **Changer seulement si les deux approuvent** | **55,831 %** | **55,126 %** |

À H+1 l'accord est aussi conservateur que la tête 2018 : 102 réparations pour 131 dommages, IC95 % du gain contre CUT [−0,249 ; −0,019] point. À J+1 : 20 réparations et 20 dommages, +0,065 point pondéré ; l’IC95 % [−0,905 ; +1,221] ne valide pas de gain. C'est un témoin utile contre l'instabilité, pas un routeur à promouvoir. Le minimum des scores a un Brier de 0,24797 sur les seuls jours en désaccord, mais ce minimum est un score prudent, pas une probabilité automatiquement calibrée.

Sorties historiques connues avant l'origine, fenêtre passée contiguë ; 24 heures exclues pour historique incomplet. Les têtes sont ajustées en TRAIN séparément, sans labels chevauchant leur frontière annuelle ; la tête commune peut garder le cas à la frontière interne entre les deux années. [Agrégats](metrics.json), carte native reconstruite selon le [pilote précédent](../20261214_valid_full_menu_sparse_router/REPORT.md), rejeu `python replay.py RACINE REGISTRE.json CARTE_NATIFS.json`. Aucune réserve 2022–26.
