# H1-909 · EQUITYCLOCK

Le calendrier des actions ne se convertit pas en tokens BTC par la seule date. Le [NYSE documente](https://www.nyse.com/trade/hours-calendars) une séance principale de 09 h 30 à 16 h à New York. Le [calendrier 2021 officiel](https://ir.theice.com/press/news-details/2020/NYSE-Group-Announces-2021-2022-and-2023-Holiday-and-Early-Closings-Calendar/default.aspx) exclut Thanksgiving et ferme à 13 h le lendemain ; le [calendrier 2016](https://ir.theice.com/press/news-details/2014/NYSE-Group-2016-Holiday-Calendar-and-Early-Closings/default.aspx) fait de même le 25 novembre 2016. L’enchère terminale est distincte du dernier pas de la grille semi-ouverte ; il faut vérifier le flux avant de l’assimiler à un prix de clôture.

| Exemple | Séance principale UTC | Minutes | Première origine H1 après la clôture |
|---|---|---:|---|
| 5 novembre 2021 (avant retour à l’heure d’hiver) | 13 h 30 → 20 h 00 | 390 | 21 h 00 |
| 8 novembre 2021 | 14 h 30 → 21 h 00 | 390 | 22 h 00 |
| 25 novembre 2021 (Thanksgiving) | fermée | 0 | aucune nouvelle clôture |
| 26 novembre 2021 (demi-séance) | 14 h 30 → 18 h 00 | 210 | 19 h 00 |

Sur **19 dates témoins**, donner la clôture à minuit UTC introduirait **12 clôtures futures**. Le calendrier naïf 16 h New York tous les jours ouvrés crée **12 origines H1** qui tomberaient en pleine séance fictive : six le jour férié, et trois pour chacune des deux clôtures avancées en 2016/2021. Une information passée portée au week-end garde son âge ; elle ne devient ni une nouvelle séance ni un rendement nul. Le jalon de mars 2020 choisi dans le protocole ne traverse en fait pas un changement d’heure aux États-Unis : les deux séances ouvrent à 13 h 30 UTC. Le décalage d’une heure est bien présent dans les jalons de novembre 2016 et 2021.

**Sources, pas encore données de modèle.** [FRED](https://fred.stlouisfed.org/data/SP500) affiche les clôtures de l’indice avec des restrictions de reproduction. [State Street](https://www.ssga.com/us/en/intermediary/etfs/state-street-spdr-sp-500-etf-trust-spy) distingue historique de valeur liquidative, midpoint de clôture et cotation ; la valeur liquidative n’est pas le cours échangé. La [documentation Alpaca](https://docs.alpaca.markets/us/docs/market-data-faq) propose l’historique SIP d’un ETF en différé, mais demande un accès authentifié ; aucun accès autorisé n’a été trouvé dans le cache vérifié. À réception d’un flux déjà autorisé, vérifier seules trois journées 2016, les noms de champ, la séance, l’enchère et les droits avant toute intégration. Ne pas inférer qu’une clôture est disponible à l’heure de séance dans un fournisseur particulier. Aucun cours importé, aucune prévision, pas de nouveau décompte canonique.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/equityclock_h1_909.py) · [Horaires et empreintes](metrics.json). Deux répliques cohérentes. Aucun accès à la réserve 2022–26.
