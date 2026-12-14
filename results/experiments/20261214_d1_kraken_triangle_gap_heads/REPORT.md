# J+1 : les raccords Kraken n’améliorent pas la direction BTC

Entraînement 2017–19, dates communes et repli TWIN hors couverture (365/366 jours en 2020, 361/364 en 2021) :

| Bras | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,696 % | 55,838 % |
| ETH/XBT natif intrabougie | 56,754 % | 54,996 % |
| Ratio USD synthétique intrabougie | 57,964 % | 56,914 % |
| Raccords natifs seuls | 57,373 % | 55,265 % |
| Raccords synthétiques seuls | 54,867 % | 54,458 % |
| Natif clôture→clôture | 53,862 % | 53,896 % |
| Synthétique clôture→clôture | 56,696 % | 55,570 % |

Le meilleur synthétique reste celui des mouvements intrabougies, reproduit à l’identique, avec bornes appariées unilatérales du gain **−1,010 et −0,565 point**. Les raccords seuls ne prennent pas le relais. En apprenant sur 2020 seulement, le bras raccords natifs approche TWIN en 2021 (**55,558 %**, 40 corrections/41 erreurs supplémentaires), mais tous les bras restent en dessous sur la précision équilibrée. Pas de preuve qu’un sélecteur causal gagne ; aucun 60 %, aucun usage de réserve.

Le diagnostic 4 h WORLD montre un effet sur la construction du token ; ce test montre qu’il ne s’est pas converti en gain J+1 ici. `metrics.json` donne les résultats par régime d’entraînement, y compris Brier. L’argument de référence NPZ est le replay TWIN déjà gelé dans `20261214_d1_kraken_native_triangle_heads`, vérifié par empreinte par le script ; les trois sources sont les préfixes horaires publics avec empreintes WORLD, sans données 2022–26.
