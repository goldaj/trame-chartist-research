# GRAM · Le volume et l’intérêt ouvert bornent les transactions, sans les identifier

Dans le modèle comptable simplifié, si V est le volume et d la variation du stock de contrats, au moins |d| transactions lient deux ouvertures ou deux fermetures. Le maximum est V, ou V−1 si V−d est impair. Les transactions qui transfèrent un contrat existant ont la parité de V−d. Par exemple, avec V=50 et d=0, **26** compositions restent possibles : de 50 transferts à 25 ouvertures doubles et 25 fermetures doubles. La direction du flux agressif n’est pas identifiée.

Vérifié exhaustivement sur **23 426 compositions** : 200 / 2 601 couples (V,d) déterminent le nombre exact par type, les autres laissent une ambiguïté. Ce n’est pas un taux de marché. En situation réelle, ne pas appliquer ces bornes à deux stocks décalés ou sans traiter expiration, exercice et corrections. Rejeu `python check.py` ; travail synthétique sans score de prévision.
