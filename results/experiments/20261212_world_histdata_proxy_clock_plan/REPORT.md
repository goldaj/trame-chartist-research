# Horloges SPXUSD et BCOUSD : le contrôle est prêt, pas le verdict

[Protocole](PROTOCOL.md) · [Code](check.py) · [Fixture synthétique](FIXTURE.json). La normalisation suit l’[EST fixe documenté pour HistData](https://www.histdata.com/f-a-q/data-files-detailed-specification/). Une [comparaison externe sur des ticks](https://pypi.org/project/tradedesk-marketdata/#description) propose une autre horloge après 2018 ; elle ne permet pas de corriger les barres M1 sans vérification. Ni le prix du BTC ni son score ne choisiront le décalage.

| Date | EST fixe | New York | Zurich moins six heures |
|---|---:|---:|---:|
| 11 janvier 2021 | +5 h | +5 h | +5 h |
| 22 mars et 3 novembre | +5 h | +4 h | +5 h |
| 12 juillet | +5 h | +4 h | +4 h |

Le code retrouve les décalages injectés aux dates discriminantes et laisse janvier indéterminé, sur **270 minutes comparables par date** dans la fixture. Deux dates de types différents sont nécessaires : juillet distingue EST fixe de deux autres hypothèses ; mars/novembre distingue New York des deux autres. Les corrélations synthétiques n’étayent aucune horloge réelle.

Aucun petit extrait original des deux sources n’a été identifié dans le cache vérifié. Je n’ai pas téléchargé les archives complètes, ni changé l’horloge. Les tests existants sur l’indice distinct ne sont pas affectés. Pour rejouer séparément chaque actif : `python check.py ORIGINAL_M1.csv TEMOIN_UTC_M1.csv` avec quatre jours préextraits (premier fichier fournisseur à points-virgules, second colonnes `open_time_utc,close`). Un simple `python check.py` lance la fixture. Aucun prix par cas, accès à la réserve ni backtest.
