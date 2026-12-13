# WORLD — Test d’horloge COT : édition du 15 juin 2021

Le [TFF officiel du 15 juin](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/financial_lf061521.htm) contient les contrats standard 133741 et micro 133742. Le [Legacy officiel du même jour](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/deacmesf061521.htm) confirme les 7 528 et 18 230 contrats ouverts, ce qui vérifie la jointure par contrat et date, pas une équivalence entre catégories de traders.

L’[annonce CFTC](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalSpecialAnnouncements/index.htm) décale la publication du vendredi 18 au lundi 21 juin. Sans heure d’édition attestée, prendre **22 juin, 00 h UTC** comme première origine de cette fixture. Le calendrier nominal à minuit le lendemain aurait pris **19 juin, 00 h UTC**, et donc exposé **72 origines H+1 ou 3 origines J+1** à l’édition future. Corriger le contenu standard + micro, l’âge et l’indicateur de nouveauté ensemble ; ne pas remettre l’âge à zéro sur une date d’observation ni au jour de publication attendu.

### Valeur et garde-fou

Fonds à effet de levier : net −2 487 contrats standard et −3 706 micro. Avec tailles 5 et 0,1 BTC, le net total vaut **−32,45 % de l’exposition ouverte**. Le bulletin fournit de quoi reconstruire **−31,54 %** pour les positions du 8 juin : c’est un témoin de calcul sur le bulletin du 15, pas une édition originale du 8. La fixture confirme un décalage d’information, pas un effet directionnel. Avant fit, il faut épingler l’édition du 8 séparément et un calendrier de publications à couverture suffisante.

```python
from datetime import datetime
nominal = datetime.fromisoformat('2021-06-19T00:00:00+00:00')
actual = datetime.fromisoformat('2021-06-22T00:00:00+00:00')
assert (actual-nominal).total_seconds()/3600 == 72
def net(a,b,x,y): return (5*a+.1*b)/(5*x+.1*y)
print(net(-2457,-3118,7566,21144), net(-2487,-3706,7528,18230))
```

Pas de fit, de prix ou de réserve. Le 22 à minuit est un choix de disponibilité conservateur, pas une mesure de la réception.