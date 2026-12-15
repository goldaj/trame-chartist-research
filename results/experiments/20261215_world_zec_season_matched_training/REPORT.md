# WORLD · Le gain ZEC ne résiste ni au train homologue ni au retrait des débuts de cotation

Sur les **mêmes 365 dates de test 2021**, mêmes logique et seuil, quatre entraînements appariés par mois et jour :

| Train | Taille | Retours seuls | Boucle stricte | Écart |
|---|---:|---:|---:|---:|
| 2019, fenêtre initiale | 274 | 50,606 % | 52,021 % | +1,415 pt |
| 2020, mêmes mois/jours | 274 | 49,669 % | 49,421 % | −0,248 pt |
| 2019, dès le 20 avril | 256 | 49,933 % | 49,379 % | −0,554 pt |
| 2020, dès le 20 avril | 256 | 48,620 % | 48,065 % | −0,554 pt |

Le train court initial commence après [le lancement du spot ZEC/USDT chez Binance le 21 mars 2019 à 04:00 UTC](https://www.binance.com/en/support/announcement/detail/360025239772). En avançant la première clôture cible au 20 avril dans les deux trains, 18 cas sont retirés de chaque train et le bonus 2019 disparaît, avec zéro réparation et deux dégradations. Cela montre une sensibilité aux premières semaines, pas un effet causal du lancement : période, marché et apprentissage demeurent imbriqués. L'avantage initial des lifts 2019−2020 a un IC95 de −0,073 à +3,532 points ; le test 2021 était déjà connu. Le résultat ne généralise pas à BTC, au dérivé Hyperliquid ou à d'autres cours. Réserve fermée ; aucun prix ou résultat individuel publié. Pour reproduire, utiliser le [script pilote épinglé](../20261215_world_zecusdt_spot_target/check.py) et les trois fichiers d'entrée conformes à ses empreintes.
