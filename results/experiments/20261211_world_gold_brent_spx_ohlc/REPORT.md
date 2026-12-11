# WORLD · Or, Brent et S&P 500 : 3 776 bougies D1 contrôlées, horloges non certifiées

Collecte USD 2017–2021, historique Yahoo Finance borné et empreintes comparées. Instruments conservés séparément :

| Identité | Bougies OHLC retenues |
|---|---:|
| [GC=F, proxy future or](https://finance.yahoo.com/quote/GC%3DF/history/) | 1 258 (1 en quarantaine) |
| [BZ=F, proxy future Brent](https://finance.yahoo.com/quote/BZ%3DF/history/) | 1 259 |
| [^GSPC, indice S&P 500](https://finance.yahoo.com/quote/%5EGSPC/history/) | 1 259 |

Les **1 259 dates des trois archives sont identiques avant quarantaine**. Sur les deux proxys futures, **11 mêmes dates** ont un index à 09 h 30 locales alors que les autres sont à minuit. Ce motif commun et le calendrier identique à l'indice ne prouvent pas l'heure d'une cotation ou d'un règlement sur les places futures. Conserver l'horodatage brut, ne pas s'en servir comme disponibilité, et ne pas supposer que le flux représente toutes les séances futures. L’or comporte 29 lignes au volume nul ou manquant, signalées séparément des prix. Le volume de l’indice n’est pas assimilable à des transactions sur un actif.

Ne pas substituer ces proxys au spot, au perpétuel ni à la série de clôtures FRED. [FRED](https://fred.stlouisfed.org/series/SP500) décrit la valeur publiée comme l'indice de clôture ; [CME](https://www.cmegroup.com/markets/metals/precious/gold/specs) distingue contrat et règlement. Pour les deux séries futures, la règle de changement de contrat du fournisseur et le délai exigent un contrôle avant une comparaison directionnelle ; pas de prix ni score publiés. [Collecte](collect.py) · [Contrôle de dates](compare_dates.py) · [Agrégats et SHA](metrics.json).
