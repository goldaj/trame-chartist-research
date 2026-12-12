# TGCR/BGCR/SOFR : historique commun, mais queues non monotones

[Protocole](PROTOCOL.md) · [Code](check.py) · `python check.py <dossier-cache>`. Trois requêtes [Markets API](https://markets.newyorkfed.org/static/docs/markets-api.html), plafond fichier 800 kB. **938 dates de transaction communes** du 2 avril 2018 au 30 décembre 2021, uniques et sans drapeau de révision dans cet extrait. La date de disponibilité d'un rejeu reste à qualifier avec calendrier et règles du [producteur](https://www.newyorkfed.org/markets/reference-rates/additional-information-about-reference-rates).

**Deux dates à mettre en quarantaine pour les quantiles** : 31 mai 2019 et 5 août 2021. Les champs non numériques ont d'abord fait échouer le contrôle d'ordre ; le rejeu hors de ces lignes ne les considère ni comme zéros ni comme taux ordinaires. Parmi 936 dates complètes, **241** ont les trois mêmes médianes et **46** d'entre elles des queues hautes distinctes. Sur ces 46, on compte 9 A, 31 B, 2 égalités positives et 4 inversions non admissibles au relais. Sur l'ensemble des 936, neuf queues hautes ne sont pas croissantes entre périmètres emboîtés. En **2021**, quatre dates à médianes égales avaient des queues distinctes, mais **aucune** ne donnait A/B : pas de transfert annuellement démontré pour [ce parseur étroit](../20261212_gram_repo_tail_relay/REPORT.md). La simple dispersion, sans hypothèse de croissance, reste une autre variable à tester.

| Série | SHA-256 |
|---|---|
| TGCR | `bfc15a68197f015de729ac3cfe690b008f07671a109143575a694b8157ec0fec` |
| BGCR | `39b8a64dd1ad1e916ef4042120e502bbc92770e9d2b982b25e86087977fca76a` |
| SOFR | `64eb0df9bfbc1bcc7de5658ace99a9b96d418ca3477a98beed2dbeb6fca95205` |

Aucune cible BTC, aucun fit, pas de réserve lue.
