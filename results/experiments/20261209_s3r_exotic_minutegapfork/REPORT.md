# H1-893 · MINUTEGAPFORK

**Le désaccord de juillet 2015 se reproduit entre les deux résolutions natives.** Sur l’heure du 20 juillet à 21:00 UTC, on obtient 60 minutes négociées dans la fenêtre ; les 60 valeurs OHLCV du miroir concordent avec la réponse native M1. Pourtant, l’agrégat de ces M1 et la réponse native H1 diffèrent sur l’ouverture, le plus bas et le volume du côté Coinbase. Le plus haut et la clôture concordent. L’écart n’est donc pas propre au miroir dans cette heure ; sa cause n’est pas identifiée. Isoler l’heure pour les tests qui exigent même source et même définition, sans corriger un cours à la main.

| Semaine | 30 min strictes → avec inactivité bornée | 5 min strictes → avec inactivité bornée |
|---|---:|---:|
| 20 juillet 2015 | 0 → 21 / 146 | 20 → 46 / 146 |
| 7 novembre 2016 | 3 → 41 / 167 | 39 → 76 / 167 |

Dans les fenêtres de 30 min considérées, Bitstamp n’a **aucun timestamp réellement absent**, mais 1 738 et 1 878 créneaux à volume nul. Les 399 et 100 absences correspondantes du miroir Coinbase ne sont pas assimilées à zéro. Le contrôle autorise au plus trois créneaux consécutifs non négociés, avec au moins 24 sur 30 (ou 4 sur 5) négociés et la dernière minute négociée ; aucune imputation n’est faite. Les 62 fenêtres communes tolérantes (contre 3 strictes) sont un test de couverture **avant** une éventuelle exclusion des heures discordantes ; ce ne sont pas des réalisations indépendantes ni un seuil optimisé. Ces semaines sont trop petites pour ajuster un modèle comparatif. Le prochain essai devra fixer à l’avance la représentation explicite du zéro et des absences, et tenir distincts caractéristiques minute et cible H1.

[Protocole avant acquisition](PROTOCOL.md) · [Code](../../../research/token_grammar/minutegapfork_h1_893.py) · [Agrégats et empreintes](metrics.json). Un GET complémentaire de 5,5 Kio, deux répliques identiques du cache. Aucun score, aucun cours brut publié, aucune réserve 2022–26 ni ordre. Depuis la racine : `python research/token_grammar/minutegapfork_h1_893.py audit CACHE_H1_892 CACHE_H1_893 /tmp/trame-gapfork.json`.
