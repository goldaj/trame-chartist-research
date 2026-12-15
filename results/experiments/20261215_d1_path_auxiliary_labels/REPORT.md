# D1 · Apprendre le chemin de la journée n’améliore pas le sens final de façon reproduite

Les têtes multinomiales séparent pendant TRAIN le signe final et le signe de l’une des demi-journées du jour cible, puis projettent les quatre classes sur la hausse du jour entier. Les demi-clôtures et signes à venir n’entrent jamais dans les variables TEST. Mutation des labels TEST et précontrôle UTC passés. Le témoin permuté conserve exactement les effectifs de classes TRAIN dans chaque mois et sens final.

| BTC hausse J+1 | 2020, 366 jours | 2021, 365 jours |
| --- | ---: | ---: |
| TWIN | 56,652 % | 55,698 % |
| Binaire direct | 57,231 % | 55,017 % |
| Signe de la première moitié comme auxiliaire | 57,705 % | 54,750 % |
| Signe de la seconde moitié comme auxiliaire | 56,909 % | 54,790 % |
| Signe de la première moitié permuté en TRAIN | 56,909 % | 55,017 % |

L’auxiliaire de début a **+0,474 point** face au binaire en 2020 (IC95 [−0,617 ; +1,575]) et **−0,267** point en 2021 [−1,903 ; +1,341]. Face au témoin permuté, IC95 [0,000 ; +1,670] puis [−1,726 ; +1,356] points. La meilleure valeur de 2020 corrige 10 décisions et en dégrade 7, puis 15/19 en 2021. Aucun signal d’utilité robuste de la trajectoire auxiliaire dans ce décodeur ; aucune nécessité de choisir un demi-horizon non reproduit.

Rejouer au checkout avec `PYTHONPATH=. python check.py`, un fil CPU. Pas de résultats par cas ni de nouvelle cible négociable, réserve fermée.