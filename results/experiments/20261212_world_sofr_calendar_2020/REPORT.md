# Monde : 251 éditions SOFR 2020, support disjoint de 2019
L'[API NY Fed](https://markets.newyorkfed.org/static/docs/markets-api.html) contient toutes les sessions prévues au [calendrier SIFMA 2020 d'époque](https://www.sifma.org/wp-content/uploads/2019/12/2020-SIFMA-Outlook.pdf#page=48), aucune des 11 fermetures entières et les six clôtures anticipées présentes. Tous les quantiles sont numériques et ordonnés ; 0 flag de révision. La garde conservatrice après la fin de fenêtre de révision laisse 249 données admissibles avant 2021 ; la règle naïve de prochain jour de semaine ouvre 11 fois trop tôt. Ni flag vide ni date effective ne prouvent le millésime de première diffusion.

| Trimestre | Transitions | Médiane varie | Queue varie | IQR varie | Queue seule varie |
|---|---:|---:|---:|---:|---:|
| T1 | 61 | 41 | 33 | 35 | 9 |
| T2 | 63 | 32 | 31 | 40 | 14 |
| T3 | 64 | 29 | 35 | 24 | 14 |
| T4 | 62 | 40 | 34 | 26 | 8 |

45 transitions de queue indépendantes **au sens descriptif de médiane inchangée**, contre 26 en [2019](../20261212_world_sofr_calendar_2019/REPORT.md), sans supposer leur indépendance statistique. Le taux médian change 142 fois contre 203 ; cette variation de régime est précisément une raison de ne pas réutiliser seulement le lot 2019 pour qualifier le signal. Aucun prix lu, pas de test BTC ici.

Rejeu `python check.py sofr.json` avec `/api/rates/secured/sofr/search.json?startDate=01/01/2020&endDate=12/31/2020&sort=postDt:1`. Empreinte SHA-256 dans le code.
