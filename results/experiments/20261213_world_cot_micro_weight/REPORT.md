# WORLD — Micro Bitcoin : le nombre de contrats fausse le poids du signal

## Contrôle de source
Comparer deux instantanés officiels CFTC TFF futures seuls : [27 avril 2021](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/financial_lf042721.htm) avant lancement et [2 novembre 2021](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/financial_lf110221.htm), où les codes CME 133741 et 133742 sont distincts. La [notification officielle CME](https://www.cmegroup.com/notices/ser/2021/03/SER-8746.html) fixe le lancement au 3 mai 2021 (date de transaction) et confirme une unité de **0,10 BTC** pour le micro ; le standard est **5 BTC**. L’intitulé abrégé du bulletin ne suffit pas pour l’unité. L’instantané n’établit pas la première publication CFTC du micro.

## Résultat reproductible
Selon le bulletin de novembre : standard, 13 512 contrats ouverts et 2 957 longs / 8 642 courts chez les fonds à effet de levier ; micro, 21 425 ouverts et 9 606 longs / 14 543 courts. Les positions nettes sont définies comme long moins court ; le total par groupe est divisé par l’open interest sur le même support. Le poids apparent du micro passe de **61,325 % des contrats à 3,074 % de l’exposition en BTC**. Le net agrégé est de **−41,489 %** en BTC, contre **−30,403 %** si on somme naïvement les contrats : **11,085 points** d’écart. Le standard seul est à −42,074 %, donc l’apport du micro au taux agrégé corrigé n’est que de 0,585 point ici.

```python
oi, net, size = (13512, 21425), (2957-8642, 9606-14543), (5, .1)
weighted_sum = lambda values: sum(v*s for v,s in zip(values,size))
print(oi[1]/sum(oi),oi[1]*size[1]/weighted_sum(oi))
print(sum(net)/sum(oi),weighted_sum(net)/weighted_sum(oi),net[0]/oi[0])
```

## Conséquence pour le token monde
Séparer le bloc standard sur support constant, le bloc micro observé et le changement de composition. Une absence du micro avant lancement ou première édition qualifiée n’est pas un zéro. Conserver les expositions pondérées, pas le total de participants par produit (un même intervenant peut apparaître dans les deux). Les chiffres futures seuls ne doivent pas être sommés avec la série combinée, qui utilise des équivalents delta des options ([méthode CFTC](https://www.cftc.gov/MarketReports/CommitmentsofTraders/ExplanatoryNotes/index.htm)). Avant une utilisation H+1/J+1, vérifier le premier bulletin et l’horodatage de publication de chaque édition ; les dates de positions ne sont pas des dates de disponibilité. Contrôle de source, sans fit, prix ni lecture de la réserve ; aucun signal de direction établi.