# D1-733 · GOLDMINUTECLOCK — une barre à la minute n'est pas forcément un cours neuf

Données source : [Binance Vision, archives spot](https://github.com/binance/binance-public-data), PAXG/USDT et BTC/USDT. Neuf ZIP et leurs checksums SHA-256 officiels vérifiés, sans publier les fichiers. Le 27 août 2020 répond 404 ; le 28, la première barre et le premier échange sont bien dans la minute qui ouvre à **12 h 00 UTC**, et sa clôture est admissible au plus tôt à 12 h 01 pour l’horloge de recherche. C'est cohérent avec [l’annonce officielle](https://www.binance.com/en/support/announcement/detail/a8971e79c00f4350b1ab27c449e1f049), sans prouver la latence publique de 2020. Sur les 720 barres après ouverture, seulement **33,89 %** enregistrent un échange ; jusqu’à 28 minutes de suite sans échange.

| Jour UTC | Minutes PAXG avec échange | Maximum sans échange | Variation à deux extrémités échangées | Variation admissible avec âge ≤5 min aux deux extrémités |
|---|---:|---:|---:|---:|
| 2020-09-01 | 30,83 % | 20 min | 12,23 % | 79,15 % |
| 2020-12-31 | 62,71 % | 11 min | 41,70 % | 97,36 % |
| 2021-05-19 | 99,03 % | 2 min | 98,19 % | 100,00 % |
| 2021-12-31 | 70,56 % | 9 min | 52,95 % | 98,82 % |

Les quatre jours complets ont toutes leurs barres et BTC échangé chaque minute. L'écart entre **12,23 % et 98,19 %** en mode strict montre pourquoi les barres vides ne doivent pas devenir des variations nulles d’or observées : cela ferait surtout apprendre les différences de liquidité. L’option causale à cinq minutes élargit la couverture mais il faut publier l’âge et tester séparément strict et retardé sur mêmes origines. Les jours ne sont pas un échantillon représentatif ; faire un inventaire de la couverture avant d’ajuster une grammaire sur PAXG. Rien avant cotation, pas de spot physique reconstruit, aucun score J+1 ou H+1 ni utilisation 2022–26.

[Protocole](PROTOCOL.md), [code de collecte et de contrôle](../../../research/token_grammar/goldminuteclock_d1_733.py), [résumé de couverture et checksums](metrics.json). `python research/token_grammar/goldminuteclock_d1_733.py goldminuteclock.json`. Source créditée : Binance Vision, [conditions et CC BY-NC-SA 4.0](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Diagnostic non commercial, aucune série de prix publiée.
