# J+1 : la cohérence des composantes CFNAI ne transfère pas

| Bras | 2020, 366 j | 2021, 364 j |
|---|---:|---:|
| TWIN | 56,696 % | 55,838 % |
| Niveau | 52,827 % | 53,800 % |
| Contribution emploi | 53,354 % | 52,054 % |
| Cohérence signée du niveau | 57,079 % | 55,265 % |
| Compensation de révision | 55,183 % | 52,797 % |
| Âge | 54,983 % | 53,664 % |

Les **six** bascules de la cohérence en 2020 donnent quatre réparations/deux dégâts, borne de l’écart −0,495 point ; en 2021, six bascules aussi mais deux réparations/quatre dégâts (Q05 −1,433). La compensation de révision abaisse Brier sur les deux lots mais ne donne pas une meilleure direction. Ce pilote exclut la période portée avant la première parution 2017, donc **36** épisodes TRAIN contre 37 au test de l’état lent : revaloriser le niveau et l’âge sur ce support pour garantir que le contraste est juste, sans confondre les anciennes valeurs. Aucune promotion. Rejeu `python check.py <CFNAI_2012_2018.xlsx> <CFNAI_2019_plus.xlsx> <TWIN_pre_2022.npz>`; 13 épisodes distincts par année test avec le mois reporté, réserve fermée.