# D1-389 SLOOS2019 — quatre éditions et un écart de 31 jours
[Protocole](PROTOCOL.md) · [Code](../../../research/s3r_d1/sloos2019_d1_389.py) · [Agrégats](metrics.json)

Les quatre résumés et leurs quatre tableaux liés ont été vérifiés. Les nombres sont des pourcentages nets de répondants déclarant un durcissement des critères C&I, calculés sur effectifs. Un signe négatif signifie un assouplissement net.

| Enquête et tableau officiel | Date affichée résumé | Date affichée tableau | Grandes/moyennes | Petites |
|---|---|---|---:|---:|
| [Janvier](https://www.federalreserve.gov/data/sloos/sloos-201901-table-1.htm) | 4 fév. | 4 fév. | +2,78 % | +4,35 % |
| [Avril](https://www.federalreserve.gov/data/sloos/sloos-201904-table-1.htm) | 6 mai | 6 juin | −4,23 % | 0,00 % |
| [Juillet](https://www.federalreserve.gov/data/sloos/sloos-201907-table-1.htm) | 5 août | 5 août | −2,82 % | −5,80 % |
| [Octobre](https://www.federalreserve.gov/data/sloos/sloos-201910-table-1.htm) | 4 nov. | 4 nov. | +5,41 % | +5,63 % |

En avril, le [résumé officiel](https://www.federalreserve.gov/data/sloos/sloos-201904.htm) et son tableau affichent des dates éloignées de 31 jours. La cause n'est pas établie; ce n'est pas une preuve que le tableau est sorti un mois plus tard. Avant toute jointure, comparer les effectifs au PDF officiel daté et conserver la date la plus tardive tant que la disponibilité originale des valeurs n'est pas établie. Onze éditions contrôlées avec les deux audits précédents. Aucun ajustement, aucune jointure BTC, réserve fermée.

Rejouer depuis la racine du dossier de recherche : `python research/s3r_d1/sloos2019_d1_389.py --fetch`, puis sans `--fetch`. Les deux agrégats reproduits sont identiques; SHA-256 `21b4ec4ffd4bbc1981fa5d79db0b0cd9b15512ec48cb15bd9f96fd764ea79a25`. Les captures HTML restent en cache, seuls les agrégats et le code sont publiés.
