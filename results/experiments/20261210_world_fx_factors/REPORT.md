# WORLD · Le bloc devises n’est pas un unique facteur dollar
Sur 500 éditions BoC en 2020–21 avec une table apprise sur 665 éditions antérieures, reconstruction du mot à deux signes CHF/USD et EUR/USD :

| Entrée de la table | Mot exact | Entropie croisée |
|---|---:|---:|
| CHF/USD seul | 76,4 % | 0,981 bit |
| EUR/USD seul | 76,2 % | 0,985 bit |
| Facteur commun seul | 73,8 % | 1,271 bit |
| Facteur commun + différentiel contemporain | 78,8 % | 1,012 bit |
| Facteur commun + différentiel retardé | 73,8 % | 1,335 bit |

Le facteur relatif aide donc à reconstruire le mot discret en complément du facteur commun, mais le mot exact n’est pas le seul critère : le champ CHF seul produit un peu moins d’erreur probabiliste. Un champ observé dévoile mécaniquement une partie de la réponse ; la comparaison n’est ni une prévision FX ni une prévision BTC. Le [contrôle d’horloge précédent](../20261210_world_boc_lag/REPORT.md) reste valable. Source [Valet BoC épinglée](https://www.bankofcanada.ca/valet/observations/group/FX_RATES_DAILY/json?start_date=2017-05-01&end_date=2021-12-31). Aucun cours ni prévision par cas publié.

`PYTHONPATH=. python research/trame_parallel/world_fx_factors.py CHEMIN_DU_JSON_VALET`, deux répétitions identiques.
